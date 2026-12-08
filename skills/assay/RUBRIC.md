# Assay Rubric — the worth scorecard

Fill one row per dimension. Every verdict needs a receipt (a path, a command run, a
grep result). Verdicts: **PASS** (worth stands) · **FIX** (gap, remediable) · **KILL**
(not worth keeping alive).

| Dimension | The question | PASS looks like | FIX looks like | KILL looks like |
|-----------|--------------|-----------------|----------------|-----------------|
| **Reachable** | Will it get invoked when relevant? | Real trigger keywords + index/hook/schedule/caller wired | Add triggers, wire index/hook, document invocation | Nothing can ever call it and it should not exist |
| **Real** | Does it do what it claims, verified by running? | Ran it, it worked | Ran it, fixed the break — or demoted the claim | Claims a capability it cannot deliver and cannot be made to |
| **Distinct** | Is it not a dupe? | No overlapping tool, or a stated real edge | Sharpen the lane + state the distinction in the header | Pure duplicate of an existing tool with no edge → extend the incumbent |
| **Legible** | One-read obvious what/how? | Header + one example say it all | Tighten description, add the disambiguating example | Incomprehensible and not worth the rewrite |
| **Earns its keep** | Value > standing upkeep? | Cheap to keep, or has a health leg | Add a health leg / reduce upkeep | Upkeep outweighs use, no fix |

**Overall:** KEEP · FIX-AND-KEEP · KILL

**Skill-scope receipt:** for **Distinct** and **Earns its keep** on a skill, pull the
invocation count — `python3 ~/.claude/skills/assay/usage.py --dead 30`. A KILL needs
"0 uses in the window + a live alternative"; without the receipt it is a recommendation,
not a kill.

## Reversibility ladder (for remediation)
- **Reversible → apply now:** edits to files created this session, adding triggers, index
  entries, hooks, header tightening.
- **Irreversible → verify then apply (no ask):** deleting non-session files, overwriting
  content we did not author, external side effects. Re-read the target; confirm the claim.
- **Escalate to the user — ONLY when:** verification shows the target contradicts intent
  (not ours / removing it destroys unaccounted work). Nothing else bounces.
