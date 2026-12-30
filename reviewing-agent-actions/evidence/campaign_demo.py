#!/usr/bin/env python3
"""Offline demo for "You Cannot Review Every Agent Action".

One person asks an agent to upgrade a library in 120 repositories. Everything is
synthetic: the repositories, the person, the library and the tools are made up, and
nothing leaves this process. The controls are real code, so the records, denials and
counts on the slides come from running this file.

    python3 campaign_demo.py

Standard library only. This is a teaching example, not production code: one process,
an in-memory log, and a key made up for each run.
"""
import hashlib
import hmac
import json
import secrets
from collections import Counter
from dataclasses import asdict, dataclass, field, replace
from itertools import count

# ---------------------------------------------------------------- question 1: the set
REPOS = {f"svc-{n:03d}": ("platform" if n % 20 == 7 else "payments") for n in range(1, 121)}
TEAMS = {"dana": {"payments"}}  # what the person who asked may change
TOOLS = {  # the whole set. There is no shell in it.
    "upgrade_dependency": {"repo", "package", "to_version"},
    "run_tests": {"repo"},
    "open_pull_request": {"repo", "title", "body"},
    "publish_release": {"repo"},
}
APPROVED = {"acme-http": "2."}  # package -> the only major version allowed
PRIVATE = {"title", "body"}  # free text: fingerprint it, don't copy it


# ---------------------------------------------------------- question 2: the authority
@dataclass(frozen=True)
class Caller:
    subject: str  # the person who asked. Never changes.
    agent: str  # what is running now
    chain: tuple = ()  # how we got here

    def delegate(self, agent):
        return replace(self, agent=agent, chain=self.chain + (self.agent,))


def decide(caller, tool, args):
    """Return (decision, rule). Anything no rule allows is denied."""
    if tool not in TOOLS or set(args) != TOOLS[tool]:
        return "deny", "not-a-known-tool"
    if REPOS.get(args["repo"]) not in TEAMS.get(caller.subject, set()):
        return "deny", "outside-requester-scope"
    if tool == "publish_release":
        return "hold", "irreversible-needs-approval"
    if tool == "upgrade_dependency":
        if not args["to_version"].startswith(APPROVED.get(args["package"], "\0")):
            return "deny", "version-not-approved"
    return "allow", f"{tool}-ok"


# ------------------------------------------------------------- question 3: the record
@dataclass
class Record:
    action: int
    subject: str
    agent: str
    chain: tuple
    tool: str
    target: str
    args: dict
    decision: str
    rule: str
    policy: str = "v1"
    outcome: str = "started"


@dataclass
class Log:
    key: bytes = field(default_factory=lambda: secrets.token_bytes(32))
    lines: list = field(default_factory=list)
    ids: count = field(default_factory=lambda: count(1))

    def fingerprint(self, value):
        return "hmac:" + hmac.new(self.key, value.encode(), hashlib.sha256).hexdigest()[:12]

    def write(self, record):
        self.lines.append(json.dumps(asdict(record)))  # append only

    def latest(self):
        rows = {}
        for line in self.lines:
            row = json.loads(line)
            rows[row["action"]] = row
        return list(rows.values())


class Crash(RuntimeError):
    pass


def act(log, world, caller, tool, crash=False, **args):
    decision, rule = decide(caller, tool, args)
    safe = {k: log.fingerprint(v) if k in PRIVATE else v for k, v in args.items()}
    rec = Record(next(log.ids), caller.subject, caller.agent, caller.chain, tool,
                 args.get("repo", "?"), safe, decision, rule)
    if decision != "allow":
        rec.outcome = "not run"
        log.write(rec)
        return None
    log.write(rec)  # before the action
    result = world.run(tool, args)
    if crash:
        raise Crash
    log.write(replace(rec, outcome=result))  # after it
    return result


class World:
    """Stand-in for source control and CI."""

    FAILING = {"svc-019", "svc-044", "svc-081"}

    def __init__(self):
        self.versions = {}

    def run(self, tool, args):
        if tool == "upgrade_dependency":
            self.versions[args["repo"]] = args["to_version"]
        if tool == "run_tests":
            return "failed" if args["repo"] in self.FAILING else "passed"
        return "done"


def campaign(log, world):
    lead = Caller("dana", "campaign-agent")
    repos = list(REPOS)
    for w in range(6):
        worker = lead.delegate(f"worker-{w + 1}")
        for repo in repos[w * 20:(w + 1) * 20]:
            # Two repositories get a version picked by a confused worker.
            version = "3.0.0" if repo in {"svc-055", "svc-090"} else "2.4.1"
            if act(log, world, worker, "upgrade_dependency", repo=repo,
                   package="acme-http", to_version=version) is None:
                continue
            if act(log, world, worker, "run_tests", repo=repo) == "passed":
                act(log, world, worker, "open_pull_request", repo=repo,
                    title="Upgrade acme-http", body=f"Upgrade acme-http in {repo}")
    act(log, world, lead.delegate("worker-1"), "publish_release", repo="svc-001")


def main():
    log, world = Log(), World()
    campaign(log, world)
    rows = log.latest()
    print("## the campaign")
    print("actions asked for:", len(rows), "| log lines:", len(log.lines))
    print("by tool:", dict(Counter(r["tool"] for r in rows)))
    print("decisions:", dict(Counter(r["decision"] for r in rows)))
    print("tests failed:", sum(r["outcome"] == "failed" for r in rows))
    print("pull requests:", sum(r["tool"] == "open_pull_request" and r["outcome"] == "done" for r in rows))

    print("\n## what a person looks at")
    for (decision, rule), n in Counter(
            (r["decision"], r["rule"]) for r in rows if r["decision"] != "allow").most_common():
        who = sorted({r["target"] for r in rows if r["rule"] == rule})
        print(f"{n:3d} {decision:5s} {rule:28s} {', '.join(who)}")

    print("\n## one record, one denial")
    print(json.dumps(next(r for r in rows if r["tool"] == "open_pull_request"), indent=1))
    print(json.dumps(next(r for r in rows if r["rule"] == "outside-requester-scope"), indent=1))

    print("\n## a tool that isn't in the set")
    act(log, world, Caller("dana", "worker-1"), "bash", command="rm -r build")
    print({k: log.latest()[-1][k] for k in ("tool", "decision", "rule", "outcome")})

    print("\n## crash after the action, before the second write")
    try:
        act(log, world, Caller("dana", "worker-2"), "upgrade_dependency", crash=True,
            repo="svc-030", package="acme-http", to_version="2.4.2")
    except Crash:
        pass
    last = log.latest()[-1]
    print("the world:", world.versions["svc-030"], "| the log:", last["target"], last["args"]["to_version"], last["outcome"])

    print("\n## 2.4.1 turns out to be bad. Who has it?")
    hit = [r for r in rows if r["tool"] == "upgrade_dependency" and r["outcome"] == "done"
           and r["args"]["to_version"] == "2.4.1"]
    prs = {r["target"] for r in rows if r["tool"] == "open_pull_request" and r["outcome"] == "done"}
    print(len(hit), "repositories upgraded,", len(prs), "with a pull request; all allowed by",
          {r["rule"] for r in hit}, "policy", {r["policy"] for r in hit})

    print("\n## a plain hash of something short")
    secret = "483920"
    leaked = hashlib.sha256(secret.encode()).hexdigest()
    tries = next(i for i in range(10 ** 6) if hashlib.sha256(f"{i:06d}".encode()).hexdigest() == leaked)
    print(f"sha256 {leaked[:12]}... -> {tries:06d} after {tries + 1:,} guesses")
    print("keyed digest, same input:", log.fingerprint(secret), "(a different key gives", Log().fingerprint(secret) + ")")
    print("same text matches again:", log.fingerprint("hello") == log.fingerprint("hello"))


if __name__ == "__main__":
    main()
