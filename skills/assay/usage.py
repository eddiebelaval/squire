#!/usr/bin/env python3
"""Assay usage receipt — read the skill-usage log and report per-skill counts.

Feeds the /assay worth gate's Distinct + Earns-its-keep verdicts: a skill with
0 invocations in the window is a candidate KILL with a receipt, not a guess.

Usage:
  python3 usage.py                 # table: every used skill, count, last-seen, days-ago
  python3 usage.py --dead 30       # skills with ZERO uses in the last 30 days
  python3 usage.py --skill form-cro   # one skill's record
  python3 usage.py --json          # machine-readable

Data source: ~/Library/Logs/skill-usage/usage.jsonl (written by the
PostToolUse(Skill) skill-usage logging hook). Cross-reference against the skill
library at ~/.claude/skills/ so "never invoked" is distinguishable from
"invoked but not installed".
"""
import json, os, sys, glob
from datetime import datetime, timezone

LOG = os.path.expanduser("~/Library/Logs/skill-usage/usage.jsonl")
SKILLS = os.path.expanduser("~/.claude/skills")

def load():
    counts, last = {}, {}
    if not os.path.exists(LOG):
        return counts, last
    for line in open(LOG, errors="replace"):
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except Exception:
            continue
        s = r.get("skill", "")
        if not s:
            continue
        counts[s] = counts.get(s, 0) + 1
        ts = r.get("ts", "")
        if ts and (s not in last or ts > last[s]):
            last[s] = ts
    return counts, last

def installed_skills():
    return sorted(os.path.basename(os.path.dirname(p))
                  for p in glob.glob(os.path.join(SKILLS, "*", "SKILL.md")))

def days_ago(ts):
    if not ts:
        return None
    try:
        d = datetime.fromisoformat(ts)
    except Exception:
        return None
    now = datetime.now(d.tzinfo) if d.tzinfo else datetime.now()
    return (now - d).days

def main(argv):
    counts, last = load()
    installed = installed_skills()

    if "--json" in argv:
        out = {s: {"count": counts.get(s, 0), "last": last.get(s),
                   "days_ago": days_ago(last.get(s)), "installed": s in installed}
               for s in sorted(set(installed) | set(counts))}
        print(json.dumps(out, indent=2)); return

    if "--dead" in argv:
        i = argv.index("--dead")
        window = int(argv[i+1]) if i+1 < len(argv) and argv[i+1].isdigit() else 30
        total_events = sum(counts.values())
        print(f"# Skills with ZERO uses in the last {window} days")
        print(f"# (log has {total_events} events; {len(counts)} distinct skills seen)")
        if total_events == 0:
            print("# NOTE: usage log is empty/young — no receipt yet. Let it accrue before killing anything.")
        for s in installed:
            da = days_ago(last.get(s))
            if counts.get(s, 0) == 0 or (da is not None and da > window):
                seen = f"last {last[s]} ({da}d)" if s in last else "NEVER"
                print(f"  {s:40s} uses={counts.get(s,0):3d}  {seen}")
        return

    if "--skill" in argv:
        i = argv.index("--skill"); s = argv[i+1]
        print(f"{s}: uses={counts.get(s,0)} last={last.get(s,'NEVER')} "
              f"days_ago={days_ago(last.get(s))} installed={s in installed}")
        return

    # default table
    rows = sorted(((counts.get(s,0), s) for s in set(installed) | set(counts)),
                  reverse=True)
    print(f"{'skill':40s} {'uses':>5s}  last-seen (days ago)")
    for c, s in rows:
        da = days_ago(last.get(s))
        tail = f"{last[s]} ({da}d)" if s in last else "never"
        flag = "" if c else "  <- 0 uses"
        print(f"{s:40s} {c:5d}  {tail}{flag}")

if __name__ == "__main__":
    main(sys.argv[1:])
