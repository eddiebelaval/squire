---
name: assay
version: 1.0.0
description: |
  The worth gate. Run a filter pass on anything we just built and answer one
  question: is this useful? If not, WHY not, and HOW do we fix it. Not a quality
  or correctness check (that is /polish, /verify, qa) — this is a WORTH check:
  will the thing ever get used, or is it an inert Q3 unknown-known the moment it
  ships. Auto-remediates: reversible fixes apply immediately, irreversible ones
  (deletes, overwrites, external effects) verify-then-apply without asking, only
  escalating when verification contradicts intent. Reports at the end; keeps the user
  out of the loop. Use when: "assay", "filter pass", "is this useful", "worth gate",
  "should this exist", "gate this build", "did we just build something inert".
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Grep
  - Glob
  - Agent
slug: assay
category: operations
complexity: complex
author: "id8Labs"
triggers:
  - "assay"
  - "assay"
tags:
  - development
  - tool-factory-retrofitted
---

# Assay — the worth gate


## Core Workflows

### Workflow 1: Primary Action
1. Analyze the input and context
2. Validate prerequisites are met
3. Execute the core operation
4. Verify the output meets expectations
5. Report results

Run this on anything we build, before declaring the build done. It is the build-time
antidote to the **unknown-known** (see `/epistemic-matrix`): capability the system
nominally has but can never surface, use, or find. The 338-skill long tail is what
happens when nothing assays a build at birth.

## What this is NOT

Not correctness (`/verify`, `/test`), not code quality (`/polish`, `code-simplifier`),
not security (`warden`, `security-review`). Those all ask *is it right?* Assay asks
*is it worth keeping alive?* A tool can pass every quality gate and still be dead on
arrival because nothing will ever invoke it. Assay catches that class and only that class.

## The rubric — 5 questions, each PASS / FIX / KILL

Score the target against `RUBRIC.md`. One line of evidence per verdict — no verdict
without a receipt (same discipline as the matrix's Q1).

1. **Reachable** — Is there a real trigger / entry point so it gets invoked when
   relevant? A skill needs discoverable trigger keywords in its description AND an index
   entry; a script needs a caller or a schedule; a doc needs something that reads it.
   *No entry point = inert = the default failure.* FIX: add trigger keywords, wire the
   index/hook/schedule, document the invocation.
2. **Real** — Does it actually do what it claims, verified by RUNNING it, not by its
   existence? A present file is not a working tool. FIX: run it, fix what breaks, or
   demote the claim to match reality.
3. **Distinct** — Does it duplicate a tool that already exists? Grep the skills/commands
   for overlap. If it is a pure dupe, the fix is usually to KILL it and extend the
   incumbent. If it overlaps but has a real edge, sharpen the lane and STATE the
   distinction in its description so future sessions route correctly.
4. **Legible** — Can a future session (or the user, cold, in 3 months) tell what it is for
   and how to invoke it in ONE read of its header? FIX: tighten the description/header,
   add the one example that removes all doubt.
5. **Earns its keep** — Does the value exceed the standing maintenance cost? Will it
   rot silently? If it has a failure mode, does it have a health leg or is it another
   unmonitored surface? FIX: add a health leg, or KILL if the upkeep outweighs the use.

**Overall verdict:**
- **KEEP** — all pass, or all failures are FIX-able and got fixed.
- **FIX-AND-KEEP** — had gaps, remediated, now keeps.
- **KILL** — pure duplicate with no edge, or fails Earns-its-keep with no viable fix.
  Recommend removal; do not delete silently (see reversibility below).

## The usage receipt (skill-scope KILL verdicts)

For skills specifically, **Distinct** and **Earns its keep** now have a hard receipt —
real invocation counts, not a guess. A `PostToolUse(Skill)` hook
(a small skill-usage logger you add to your hooks) logs every skill invocation to
`~/Library/Logs/skill-usage/usage.jsonl`. Read it with the bundled helper:

```
python3 ~/.claude/skills/assay/usage.py --dead 30   # skills with 0 uses in 30 days
python3 ~/.claude/skills/assay/usage.py --skill form-cro
python3 ~/.claude/skills/assay/usage.py --json
```

**The rule:** a skill-scope **KILL** verdict requires the receipt. "Looks redundant" is a
FIX-or-recommend at most; "0 invocations in the window AND a live alternative exists" is a
KILL you can act on. The helper refuses to lie about a young log — if the log has too few
events to judge, it says so, and the verdict stays a recommendation until data accrues.
This is verify-before-reporting applied to worth: no KILL without a usage receipt.

Note the instrument is forward-looking — it counts from install (2026-07-14) onward. Until
the window fills, consolidation clusters (CRO, review, …) stay recommendations, not kills.

## Execution contract (autonomous — the user stays out of the loop)

1. **Identify the target.** Default: the thing we just built this session. Or a named
   artifact/path passed as an argument.
2. **Run the 5-question rubric.** Gather real evidence per dimension (read the file, run
   it, grep for dupes). For heavy sweeps, spawn a subagent and keep only findings.
3. **Classify each remediation as reversible or irreversible.**
   - **Reversible** — edits to files we created this session, adding trigger keywords,
     adding an index entry, wiring a hook, tightening a header. → **Apply immediately.**
   - **Irreversible** — deleting a file, overwriting content we did NOT create,
     external side effects (push, send, external write). → **Verify first, then apply
     without asking:** re-read the target, confirm the claim that justifies the action
     is still true. Deleting something we ourselves created this session is effectively
     reversible (git) — proceed. **Only escalate to the user when verification contradicts
     intent** — the target turns out to be something we did not create, or removing it
     would destroy work the assay did not account for. That single case bounces; nothing
     else does.
4. **Report at the end.** A compact verdict table + what was fixed + what was killed +
   the one line that needs the user, if any. Close in showrunner Call/Alt if a judgment
   call remains.

## Report shape

```
ASSAY — <target> — <KEEP | FIX-AND-KEEP | KILL>

| Dimension       | Verdict | Evidence / action |
|-----------------|---------|-------------------|
| Reachable       | ...     | ...               |
| Real            | ...     | ...               |
| Distinct        | ...     | ...               |
| Legible         | ...     | ...               |
| Earns its keep  | ...     | ...               |

Fixed (reversible, applied): ...
Fixed (irreversible, verified then applied): ...
Killed / recommend killing: ...
Needs the user (only if verification contradicted intent): ...
```

## Failure modes to avoid
- **Collapsing into /polish.** If you find yourself checking code quality or correctness,
  stop — that is a different gate. Assay only judges worth.
- **Verdict without a receipt.** "Seems useful" is not a PASS. Run it, grep it, read it.
- **Silent deletion.** A KILL verdict on something we did not create this session gets
  verified, and if the target contradicts intent it escalates — it never deletes blind.
- **Rubber-stamping our own work.** The gate exists to kill things; a run that never
  finds a FIX or KILL on a fresh build is probably not looking hard enough.
