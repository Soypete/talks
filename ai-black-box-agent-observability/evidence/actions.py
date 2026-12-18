"""Reproduce the "more power" evidence in talk.md, offline.

Runs the action code from Soypete/iam_pedro pull request 119 (commit fba7da6, open, not
deployed) on the synthetic message sc-01. The policy service and Discord are stand-ins
and the clock is set by this script, so nothing is sent anywhere.

Run it from that branch's clef-moderator folder:
    uv run --frozen python /path/to/actions.py
"""

import asyncio
import json
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from clef.actions.executor import ActionExecutor
from clef.actions.kei import AuthzResult
from clef.actions.plan import plan_action
from clef.actions.policy import load_action_policy
from clef.actions.store import ActionLog, prior_likely_flags
from clef.db import connect
from clef.messageset import load_message_set
from clef.review.demo import recorded_flag
from clef.review.store import ReviewStore

OWNER = 444444444444444444
NOW = datetime(2026, 11, 23, 12, 10, tzinfo=UTC)  # sc-01 is "posted" at 12:00


class Allow:
    async def authorize(self, action):
        return AuthzResult(permitted=True, reason="permit", span_id="span-1",
                           session_id="session-1", policy_id="policy-1")


class Discord:
    calls = []

    async def set_timeout(self, guild_id, user_id, until, reason):
        self.calls.append(("set_timeout", until and until.isoformat(), reason))


class Crash(ActionLog):
    def record(self, *args, **kwargs):
        raise SystemError("illustrative crash before the log write")


async def main():
    conn = connect(Path(tempfile.mkdtemp()) / "m.db")
    review = ReviewStore(None, conn)
    messages = load_message_set(Path("fixtures/messageset/v1.jsonl"))
    flag = review.get(review.add_flag(recorded_flag(
        "sc-01", messages, Path("fixtures/results/v2.jsonl"), message_id=1, scored_at=NOW)))
    policy = load_action_policy(Path("policy/actions.v1.json"))
    plan = plan_action(flag, policy, prior_likely_flags(conn), NOW)
    late = plan_action(flag, policy, prior_likely_flags(conn), NOW.replace(hour=14))
    print("plan at 12:10:", plan.kind.value, plan.duration_s, plan.reason, "| at 14:10:", late)

    def executor(log):
        return ActionExecutor(log, Allow(), Discord(), owner_user_id=OWNER, rules_url="-",
                              warn_min_interval_s=600, clock=lambda: NOW)

    def rows():
        return [dict(r) for r in conn.execute("SELECT * FROM actions")]

    try:
        await executor(Crash(conn)).execute(plan)
    except SystemError as err:
        print("crash:", err, "\nDiscord calls:", Discord.calls, "\naction rows:", rows())
    Discord.calls.clear()
    run = executor(ActionLog(conn))
    done = await run.execute(plan)
    print("stranger undo:", await run.undo(done.action_id, 777777777777777777))
    print("owner undo:", await run.undo(done.action_id, OWNER))
    print("Discord calls:", json.dumps(Discord.calls))
    for row in rows():
        print(json.dumps(row))


asyncio.run(main())
