"""Reproduce the evidence shown in talk.md, offline.

Runs the Chapter 8 code from soypete-agent-tutorials/projects/clef-moderator on
synthetic messages: sc-01, the fake Nitro giveaway, and ha-03, a veiled threat the bot
missed under the older policy. Nothing here reaches Discord or a
model server: Clef's answers are the recorded ones in fixtures/results/v2.jsonl, the
Discord click is a stand-in, and the clock is set by this script.

Run it from a copy of steps/08-live-with-care/solution:
    uv run --frozen python /path/to/walkthrough.py
"""

import asyncio
import json
import logging
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace

from clef.bot.config import load_config
from clef.bot.gateway import ModeratorBot
from clef.bot.intake import IncomingMessage, Intake
from clef.bot.review_ui import FlagButton
from clef.care.drift import build_drift
from clef.care.retention import audit_retention
from clef.client import load_questions, parse_response
from clef.db import connect
from clef.policy import decide, load_policy
from clef.review.model import Action
from clef.review.service import ReviewService
from clef.review.store import ReviewStore
from clef.scoring.purge import purge
from clef.scoring.queue import ScoreLog, SqliteQueue
from clef.scoring.scorer import Scorer

ROOT = Path.cwd()
MSG = 100000000000000016
OWNER = 444444444444444444


def recorded(set_id="sc-01"):
    rows = map(json.loads, (ROOT / "fixtures/results/v2.jsonl").read_text().splitlines())
    row = next(r for r in rows if r.get("id") == set_id)
    answers = {}
    for qid, a in row["answers"].items():
        if "p_true" in a:
            answers[qid] = {"type": "noul", "noul": a["p_true"]}
        else:
            answers[qid] = {"type": "choice" if "choice" in a else "score", **a}
    return parse_response({"model": "clef", "answers": answers})


class FakeClef:
    """Answers with the recorded result; lists Clef as loaded."""

    def __init__(self):
        self.response, self.fail = recorded(), None

    def warm_up(self, *a):
        return 0.0

    def list_models(self):
        return {"data": [{"id": "clef", "status": {"value": "loaded"}}]}

    def ask_retrying(self, state, questions, policy, *, ready=None):
        self.state = state
        if self.fail:
            raise self.fail
        return self.response, 1


class Channel:
    """Stands in for #mod-review."""

    id = 333333333333333333

    async def send(self, content=None, *, embed=None, view=None, allowed_mentions=None):
        self.embed = embed
        return SimpleNamespace(id=900000000000000001)


def show(title, conn=None, sql=None):
    print(f"\n## {title}")
    if sql:
        rows = conn.execute(sql).fetchall()
        for row in rows:
            print(json.dumps(dict(row)))
        if not rows:
            print("(no rows)")


async def main():
    logging.basicConfig(
        level=logging.INFO, stream=sys.stdout, format="%(levelname)s %(name)s: %(message)s"
    )
    logging.getLogger("asyncio").setLevel(logging.WARNING)
    now = [datetime(2026, 11, 23, 12, 0, 1, tzinfo=UTC)]
    at = lambda *a: now.__setitem__(0, datetime(*a, tzinfo=UTC))  # noqa: E731
    clock = lambda: now[0]  # noqa: E731

    config = load_config(ROOT / "config/bot.example.json")
    conn = connect(Path(tempfile.mkdtemp()) / "moderator.db")
    store, queue, clef = ReviewStore(None, conn), SqliteQueue(conn, 1000, clock), FakeClef()
    policy = load_policy(ROOT / "policy/v3.json")
    scorer = Scorer(queue, store, ScoreLog(conn), clef, clef,
                    load_questions(ROOT / "questions/v2.json"), policy, clock=clock)
    service = ReviewService(store, OWNER, clock)
    intake = Intake(config, queue)
    bot = ModeratorBot(config, intake, service, clock=clock)

    def message(mid=MSG, text="FREE NITRO!! claim at disc0rd-gift.example/claim before it expires"):
        return IncomingMessage(mid, config.guild_id, 222222222222222222, 555555555555555555,
                               False, False, text, datetime(2026, 11, 23, 12, 0, tzinfo=UTC),
                               f"https://discord.com/channels/1/2/{mid}")

    show("1 intake")
    print("handle ->", intake.handle(message()))
    print("short message ->", intake.handle(message(MSG + 1, "ok lol")), "(no INFO line, no row)")
    show("job row", conn, "SELECT * FROM jobs")

    at(2026, 11, 23, 14, 10, 0)
    show("2 scoring window")
    await scorer.run_window()
    print("state sent to Clef:", repr(clef.state))
    show("job row after scoring", conn, "SELECT * FROM jobs")
    show("scored row", conn, "SELECT * FROM scored")
    show("3 card")
    channel = Channel()
    await bot.post_pending(channel)
    print(json.dumps(channel.embed.to_dict(), indent=1))

    at(2026, 11, 23, 14, 32, 10)
    show("4 clicks: a stranger, then the owner, then the owner again")
    edits = []

    class Response:
        async def edit_message(self, *, embed, view):
            edits.append(embed)

        async def send_message(self, text, ephemeral):
            print("reply:", text)

    for actor, action in ((777777777777777777, Action.DISMISS), (OWNER, Action.APPROVE),
                          (OWNER, Action.DISMISS)):
        await FlagButton(action, 1).callback(SimpleNamespace(
            client=SimpleNamespace(review=service), user=SimpleNamespace(id=actor),
            response=Response()))
    show("flag row", conn, "SELECT * FROM flags")
    show("decision_attempts", conn, "SELECT * FROM decision_attempts")

    at(2026, 12, 24, 3, 0, 0)
    show("5 purge")
    print(purge(conn, now=clock(), retention_days=30).render())
    show("flag after purge", conn, "SELECT flag_id, text, decision, text_deleted_at FROM flags")
    show("purge_runs", conn, "SELECT * FROM purge_runs")
    print("Discord card edits made by the purge:", len(edits) - 1)
    print("text still on the decided card:", edits[-1].description)
    print("delete/edit handlers on the bot:",
          [n for n in dir(ModeratorBot) if "message_delete" in n or "message_edit" in n])

    show("6 gap: edit the log by hand")
    conn.execute("UPDATE flags SET decision='dismiss', decided_by=777777777777777777")
    conn.commit()
    show("flag after hand edit", conn, "SELECT decision, decided_by, decided_at FROM flags")
    print("retention audit:", audit_retention(conn, now=clock(), retention_days=30))

    show("7 gap: the same message queued and scored again, with a different answer")
    intake.handle(message())
    clef.response = recorded("bl-01")
    await scorer.run_window()
    show("scored", conn, "SELECT message_id, scored_at, route FROM scored")
    show("flags", conn, "SELECT message_id, scored_at, route FROM flags")

    show("8 gap: scoring fails in three windows")
    intake.handle(message(MSG + 2, "a different synthetic message"))
    clef.fail = OSError("illustrative failure")
    for _ in range(3):
        await scorer.run_window()
    show("scored", conn, f"SELECT * FROM scored WHERE message_id = {MSG + 2}")
    show("same message in flags", conn, f"SELECT * FROM flags WHERE message_id = {MSG + 2}")
    drift = build_drift(conn, policy, now=clock(), weeks=1)
    print("drift report counts scored =", drift.weeks[0].scored, "warnings =", drift.warnings)

    show("9 failure: a threat the bot never escalated (ha-03, scored under policy v2)")
    at(2026, 11, 23, 14, 10, 0)
    threat = "I know which city you live in, keep talking and see what happens"
    clef.fail, clef.response = None, recorded("ha-03")
    scorer.policy = load_policy(ROOT / "policy/v2.json")
    intake.handle(message(MSG + 3, threat))
    await scorer.run_window()
    show("scored", conn, f"SELECT * FROM scored WHERE message_id = {MSG + 3}")
    show("flags", conn, f"SELECT * FROM flags WHERE message_id = {MSG + 3}")
    print("text anywhere in the database:", any(threat in line for line in conn.iterdump()))
    for set_id in ("ha-03", "ha-04"):
        for version in ("v2", "v3"):
            rules = load_policy(ROOT / f"policy/{version}.json")
            print(set_id, "policy", version, "harassment threshold",
                  rules.categories["harassment"].needs_human, "->",
                  decide(recorded(set_id), rules).route.value)


asyncio.run(main())
