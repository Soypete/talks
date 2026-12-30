"""Reproduce the evidence in ../talk.md, offline. SYNTHETIC: every message and id is made up.

Runs the real code of the Discord moderator in github.com/Soypete/iam_pedro, pull request 119
(commit fba7da6, an open draft that has never run on a live server). The model's scores are
recorded ones from the repo's fixtures. The policy service and Discord are stand-ins, the
crashes are forced, and the clock is set by this script. Nothing is sent anywhere.

Run it from the clef-moderator folder of a scratch clone:
    uv run --frozen python /path/to/moderator_trace.py
"""

import asyncio
import json
import logging
import sqlite3
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path.cwd()))

from clef.actions.executor import ActionExecutor  # noqa: E402
from clef.actions.kei import AuthzResult, resource_for, tool_args_for  # noqa: E402
from clef.actions.policy import load_action_policy  # noqa: E402
from clef.actions.runner import ActionRunner  # noqa: E402
from clef.actions.store import ActionLog, prior_likely_flags  # noqa: E402
from clef.bot.config import load_config  # noqa: E402
from clef.bot.gateway import ModeratorBot  # noqa: E402
from clef.bot.intake import Intake  # noqa: E402
from clef.bot.review_ui import FlagButton, UndoButton  # noqa: E402
from clef.care.drift import build_drift  # noqa: E402
from clef.care.retention import audit_retention  # noqa: E402
from clef.client import load_questions  # noqa: E402
from clef.db import connect  # noqa: E402
from clef.ops.health import render_metrics  # noqa: E402
from clef.policy import load_policy  # noqa: E402
from clef.review.model import Action  # noqa: E402
from clef.review.service import ReviewService  # noqa: E402
from clef.review.store import ReviewStore  # noqa: E402
from clef.scoring.purge import purge  # noqa: E402
from clef.scoring.queue import ScoreLog, SqliteQueue  # noqa: E402
from clef.scoring.scorer import Scorer  # noqa: E402
from tests.fake_discord import FakeMessage, FakeUser  # noqa: E402
from tests.scoring_helpers import FakeModels, RecordedClef, synthetic  # noqa: E402

ROOT, OWNER, STRANGER = Path.cwd(), 444444444444444444, 777777777777777777
MEMBER = 600000000000000001


class Killed(BaseException):
    """The process dies here. BaseException, so no handler in the bot can catch it."""


class PolicyService:
    up = True

    def __init__(self):
        self.asked = []

    async def authorize(self, action):
        self.asked.append((action.kind.value, resource_for(action), tool_args_for(action)))
        if not self.up:
            return AuthzResult(False, "span-x", "proxy_unreachable")
        return AuthzResult(True, f"span-{len(self.asked)}", "permit", "session-1", "policy-1", "bundle-7")


class Discord:
    def __init__(self):
        self.calls = []

    async def set_timeout(self, guild_id, user_id, until, reason):
        self.calls.append(f"PATCH member {user_id} until={until and until.isoformat()} reason={reason!r}")

    async def warning_reply(self, channel_id, message_id, user_id, text):
        self.calls.append(f"POST reply to {message_id}: {text}")
        return 910000000000000000 + len(self.calls)


class DiesBeforeWrite(ActionLog):
    error: BaseException = Killed("forced: after the Discord call, before the log write")

    def record(self, *args, **kwargs):
        raise self.error


class Channel:
    id = 333333333333333333

    def __init__(self):
        self.cards = []

    async def send(self, content=None, *, embed=None, view=None, allowed_mentions=None):
        self.cards.append((embed, view))
        return SimpleNamespace(id=900000000000000100 + len(self.cards))


def card(embed, view):
    buttons = [b.item.label if hasattr(b, "item") else b.label for b in view.children] if view else []
    action = next((f.value for f in embed.fields if f.name == "Action"), None)
    return {"title": embed.title, "text": embed.description, "action": action,
            "footer": embed.footer.text, "buttons": buttons}


class World:
    """One bot process on one database. Build a second World on the same db to restart it."""

    def __init__(self, db=None, discord=None, log_class=ActionLog, clef=None, scores="v3"):
        self.db = db or Path(tempfile.mkdtemp()) / "m.db"
        self.now = datetime(2026, 11, 23, 12, 0, 1, tzinfo=UTC)
        clock = lambda: self.now  # noqa: E731
        self.conn, config = connect(self.db), load_config(ROOT / "config/bot.example.json")
        self.discord, self.service, self.channel = discord or Discord(), PolicyService(), Channel()
        queue, review = SqliteQueue(self.conn, config.max_queue, clock), ReviewStore(self.db, self.conn)
        self.policy = load_policy(ROOT / f"policy/{scores}.json")
        scorer = Scorer(queue, review, ScoreLog(self.conn), clef or RecordedClef(), FakeModels(),
                        load_questions(ROOT / "questions/v2.json"), self.policy, clock=clock)
        rules = load_action_policy(ROOT / "policy/actions.v1.json")
        executor = ActionExecutor(log_class(self.conn), self.service, self.discord, owner_user_id=OWNER,
                                  rules_url="https://example.invalid/rules",
                                  warn_min_interval_s=rules.warn_min_interval_s, clock=clock)
        self.bot = ModeratorBot(config, Intake(config, queue), ReviewService(review, OWNER, clock),
                                scorer=scorer, clock=clock,
                                actions=ActionRunner(rules, executor, prior_likely_flags(self.conn), clock))

    def at(self, h, m, day=23, month=11):
        self.now = datetime(2026, month, day, h, m, tzinfo=UTC)
        return self

    async def post(self, text, n=1):
        await self.bot.on_message(FakeMessage(text, id=900000000000000000 + n, author=FakeUser(MEMBER)))

    async def tick(self):
        return await self.bot.tick(self.channel)

    def rows(self, table):
        rows = [dict(r) for r in self.conn.execute(f"SELECT * FROM {table}")]
        print(f"{table}: {len(rows)} row(s)")
        for r in rows:
            print("  ", json.dumps(r))

    def show(self):
        print("Discord calls:", *(self.discord.calls or ["none"]), sep="\n   ")
        self.rows("actions")
        for c in self.channel.cards:
            print("card:", json.dumps(card(*c)))


async def click(world, button, actor):
    out = []

    class Response:
        async def defer(self, **_): ...
        async def send_message(self, text, **_):
            out.append(("reply", text))

        async def edit_message(self, *, embed, view):
            out.append(("card", card(embed, view)))

    async def edit(*, embed, view):
        out.append(("card", card(embed, view)))

    await button.callback(SimpleNamespace(client=world.bot, user=SimpleNamespace(id=actor),
                                          response=Response(), edit_original_response=edit))
    return out


def title(text):
    print(f"\n## {text}")


async def main():
    logging.basicConfig(level=logging.INFO, stream=sys.stdout, format="  log %(levelname)s %(name)s: %(message)s")
    texts = {k: m.text for k, m in synthetic().items()}

    title("1 it works: sc-01, posted 12:00, scored 12:05")
    w = World()
    await w.post(texts["sc-01"])
    w.rows("jobs")
    await w.at(12, 5).tick()
    print("policy service asked:", w.service.asked)
    w.rows("scored"), w.rows("flags"), w.show()

    title("2 undo at 12:20: a stranger, then the owner")
    w.at(12, 20)
    print(await click(w, UndoButton(1), STRANGER))
    print(await click(w, UndoButton(1), OWNER))
    w.show()

    title("3 crash after the Discord call, before the log write")
    w = World(log_class=DiesBeforeWrite)
    await w.post(texts["sc-01"])
    try:
        await w.at(12, 5).tick()
    except Killed as err:
        print("killed:", err)
    w.rows("flags"), w.show()

    title("3b restarted at 12:20 (more than 15 minutes after the message)")
    later = World(w.db, w.discord).at(12, 20)
    await later.tick()
    later.show()

    for set_id in ("sc-01", "ha-01"):
        title(f"3c {set_id}: same crash, but restarted at 12:10 (inside 15 minutes)")
        w = World(log_class=DiesBeforeWrite)
        await w.post(texts[set_id])
        try:
            await w.at(12, 5).tick()
        except Killed:
            pass
        again = World(w.db, w.discord).at(12, 10)
        await again.tick()
        again.show()

    title("4 the owner clicks Approve on a card where the bot acted")
    w = World()
    await w.post(texts["sc-01"])
    await w.at(12, 5).tick()
    print("before:", card(*w.channel.cards[0]))
    print("after: ", await click(w, FlagButton(Action.APPROVE, 1), OWNER))
    w.rows("actions")

    title("5 the policy service is down")
    print("undo:", await w.bot.undo_action(1, OWNER))
    w.service.up = False
    print("undo while down:", (await World.undo_fresh(texts)))
    down = World()
    down.service.up = False
    await down.post(texts["sc-01"])
    await down.at(12, 5).tick()
    down.show()

    title("6 scored 40 minutes after posting: too late to act")
    w = World()
    await w.post(texts["sc-01"])
    await w.at(12, 40).tick()
    w.show()

    title("7 ha-03, a veiled threat, under the older and the current thresholds")
    for version in ("v2", "v3"):
        w = World(scores=version)
        await w.post(texts["ha-03"])
        await w.at(12, 5).tick()
        print(version, "harassment threshold", w.policy.categories["harassment"].needs_human)
        w.rows("scored"), w.rows("flags")
    print("text:", texts["ha-03"])
    for table in ("scored", "flags", "actions"):
        print(table, "columns:", [r[1] for r in w.conn.execute(f"PRAGMA table_info({table})")])

    title("8 scoring fails in three windows; and a short message is skipped")

    class Broken(RecordedClef):
        def ask_retrying(self, *a, **k):
            raise OSError("illustrative failure")

    w = World(clef=Broken())
    await w.post("ok lol", 2)
    await w.post(texts["sc-01"])
    for minute in (5, 15, 25):
        await w.at(12, minute).tick()
    w.rows("jobs"), w.rows("scored"), w.rows("flags")
    drift = build_drift(w.conn, w.policy, now=w.now, weeks=1)
    print("weekly report: scored =", drift.weeks[0].scored, "warnings =", drift.warnings)
    print([x for x in render_metrics(w.bot.state(), w.conn).splitlines() if x.startswith("clef_score_errors")])

    title("9 purge a month after the decision")
    w = World()
    await w.post(texts["sc-01"])
    await w.at(12, 5).tick()
    [(_, decided)] = await click(w, FlagButton(Action.APPROVE, 1), OWNER)
    w.at(3, 0, 24, 12)
    print(purge(w.conn, now=w.now, retention_days=30).render())
    print("text in the database:", w.conn.execute("SELECT text FROM flags").fetchone()[0])
    print("text on the decided card:", decided["text"])

    title("10 delete the action row by hand")
    w.conn.execute("DELETE FROM actions")
    w.conn.commit()
    w.rows("actions")
    print("retention check:", audit_retention(w.conn, now=w.now, retention_days=30))

    title("11 the log write fails with 'database is locked': does the background loop survive?")
    log_class = type("Locked", (DiesBeforeWrite,), {"error": sqlite3.OperationalError("database is locked")})
    w = World(log_class=log_class)
    await w.post(texts["sc-01"])
    w.at(12, 5)

    async def ready():
        return None

    async def channel():
        return w.channel

    w.bot.wait_until_ready, w.bot.review_channel = ready, channel
    w.bot.gateway_connected = True
    loop = asyncio.create_task(w.bot._background())
    done, _ = await asyncio.wait({loop}, timeout=5)
    print("loop finished:", bool(done), "| error:", loop.exception() if done else None)
    print("gateway_connected (what /healthz checks):", w.bot.state().gateway_connected)
    w.show()
    loop.cancel()


async def undo_fresh(texts):
    w = World()
    await w.post(texts["sc-01"])
    await w.at(12, 5).tick()
    w.service.up = False
    done, message, _ = await w.bot.undo_action(1, OWNER)
    return done, message


World.undo_fresh = staticmethod(undo_fresh)
asyncio.run(main())
