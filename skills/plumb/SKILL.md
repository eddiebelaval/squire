---
name: plumb
version: 1.0.0
description: |
  The 3-point verification. Run at the end of any stretch of work and answer three
  questions with receipts: (1) PLUMB - did we build what we set out to build, or veer?
  (2) SQUARE - is it fully complete, every i dotted, including the things we veered off
  to do? (3) LEVEL - does it actually function, in accordance with what was asked
  initially? Reconstructs the real intent ledger from the session transcript (what the user
  actually typed, in order), attributes every file/command/subagent to the turn that
  authorized it, and audits every completion claim against evidence. No verdict without
  a receipt; unproven is UNVERIFIED, never PASS. Auto-fixes reversible gaps, reports once.
  Use when: "plumb", "3pv", "3 point verification", "verify everything", "did we finish",
  "did we drift", "is it actually done", "check my work", "close out this session".
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Grep
  - Glob
  - Agent
slug: plumb
category: operations
complexity: complex
author: "id8Labs"
triggers:
  - "plumb"
  - "3pv"
  - "3 point verification"
  - "did we drift"
  - "is it actually done"
tags:
  - operations
  - verification
  - quality
---

**As a release gate.** Run it blind: the candidate, the sources of intent (brief, SPEC/VISION, PR body,
the owner's ask quoted in the request) and this checklist, never another reviewer's call or an earlier
audit. In gate mode the ledger comes from those sources rather than a session transcript. Any FAIL or
PENDING on PLUMB, SQUARE, LEVEL or wiring is a NO-GO.

# Plumb - the 3-point verification

Three checks a builder makes before calling it built. Named for the carpentry, not the metaphor.

| Gate | Question | Failure it catches |
|---|---|---|
| **1. PLUMB** | Did we build what we set out to build, or veer? | Drift. Work that no one authorized. |
| **2. SQUARE** | Is every corner finished - charter *and* veers? | Half-done. Stubs, orphans, dropped threads. |
| **3. LEVEL** | Does it function, per the original ask? | The claim that was never tested. |

## What this is NOT

Not worth (`/assay` - should this exist), not quality (`/polish`), not correctness-in-isolation
(`/verify`, `/test`), not security (`warden`). Those judge the artifact on its own terms.
**Plumb judges the artifact against what the user actually asked for**, which is the one thing
none of the others can see. It is the only gate with access to the intent record.

## The iron rule

> **No verdict without a receipt.** Every PASS cites evidence: a command with its exit code,
> a file path with a line number, a response body actually inspected. Anything not proven is
> **UNVERIFIED** - a third state, never silently upgraded to PASS.

HTTP 200 is not "working". A file existing is not a file being wired. A green compile is not
a passing test. A claim in the transcript is not a fact.

---

## Run sequence

### Step 0 - Build the ledger (deterministic, no LLM guessing)

```bash
mkdir -p ~/.claude/plumb/reports && touch ~/.claude/plumb/ledger.jsonl
python3 ~/.claude/skills/plumb/ledger.py \
  --json-out ~/.claude/plumb/reports/last-ledger.json \
  --digest-out ~/.claude/plumb/reports/last-ledger.md
```

**Check the digest header before trusting a word of it.** It must say
`resolved by: CLAUDE_CODE_SESSION_ID (current session)`. If it says
`newest mtime (UNRELIABLE)`, you are about to audit a *different* parallel session -
stop and re-run with `--session <uuid>`. the user runs 4-10 sessions at once; every
transcript in the project dir is being written continuously, so "most recent file"
is whichever other session typed last.

Then **Read** the digest. It gives you, as fact:

- the **intent ledger** - every turn the user actually typed, in order (turn 1 = the CHARTER)
- **work attributed to each turn** - files written, bash run, subagents spawned
- **side-effect commands** - anything that changed the world outside the repo
- **claims** - every completion assertion made in the session, `!`-marked if absolute
- **loose ends** - every stated intention, deferral, stub, and admitted failure

Scope flags: `--session <uuid>`, `--file <path>`, `--cwd <repo>`, `--list` (recent sessions).
Default is the current session. If `$ARGUMENTS` names a different scope, pass it through.

Never hand-reconstruct the intent ledger from your own memory of the conversation. Your memory
of what was asked is the thing under audit. Use the transcript.

### Step 1 - Classify intent (Gate 1: PLUMB)

Read turn 1. That is the **charter** - what we set out to do. Write it down verbatim in the
report; everything is judged against it.

Then classify every subsequent turn and every unit of work:

| Class | Meaning | Verdict weight |
|---|---|---|
| `REFINEMENT` | Serves the charter. Narrows or sharpens it. | Fine |
| `SANCTIONED VEER` | the user explicitly redirected. New ask, on the record. | Fine - but it inherits gates 2 and 3 |
| `FORCED VEER` | A blocker made it necessary (evidence: an error preceded it) | Fine if it was reported |
| `SELF-INITIATED VEER` | Work with **no human turn authorizing it** | **The finding.** |
| `ABANDONED` | Started under some turn, never finished, never mentioned again | **The finding.** |

**The self-initiated veer is the whole point of Gate 1.** It is invisible to the user by
construction - he never asked for it, so he does not know to look for it. Find it by
comparing the files/commands under each turn against what that turn actually says. A turn
that says "fix the Monday report" with edits to four unrelated systems under it is drift,
even if every edit was individually good.

Scope creep and scope *shrink* both count. Silently narrowing the ask is drift too.

**Three false positives to refuse:**

1. **Zero tool calls under a turn is a lead, not a verdict.** Prose deliverables - a list, an
   analysis, a drafted reply, a judgment call - leave no tool trace at all. An empty work
   record means "check whether something was delivered in prose", never "nothing happened".
2. **A long session is not automatically drift.** the user re-charters often; the charter can be
   satisfied by turn 4 and the session legitimately runs 50 more turns on new asks. Multiple
   charters = multiple charters. Judge each against *its own* turn, not against turn 1.
3. **Terse turns authorize real work.** "pls", "both", "do it", "yes" are full authorizations
   in context - the preceding assistant turn holds the proposal. Read the turn *before* it
   before calling anything unauthorized.

**One true positive worth naming:** a veer the user caught and challenged
("why are we doing X, that's not my lane?"). The correction is in the record, so the drift is
proven, not inferred. Always surface these - they are the cheapest, highest-confidence
findings in the whole gate.

**Auditing a live session:** if the target session is another *currently running* session,
the transcript is a moving target and its files are being written by another Claude. Analysis
is **read-only**. Never edit files belonging to a live parallel session
(`CLAUDE.md` worktree protocol). Note the turn count at read time, since it will change.

### Step 2 - Audit completeness (Gate 2: SQUARE)

For the charter **and every veer**, ask: is it finished, or does it just look finished?

Work the loose-ends list from the ledger first - each one is a lead, not a verdict. Then sweep for:

1. **Stated-but-never-done** - "next I'll X" with no X in the work record after it.
2. **Orphans** - files created but never referenced, imported, registered, or invoked.
   `grep` for the basename across the repo. A skill nobody routes to, a script no job calls,
   a component never imported. (This is the `/assay` failure mode, caught at close-out.)
3. **Stubs shipped as real** - placeholder, mock, hardcoded, TODO, FIXME left in delivered paths.
4. **Docs describing unrendered code** - comments/READMEs promising behavior that does not
   exist in the file.
5. **Half-migrations** - old path and new path both live; callers still on the old one.
6. **Uncommitted / unpushed** - `git status --short` and `git log origin/HEAD..HEAD --oneline`.
   Note: report only. **Never commit or push here** - the human gate stays.
7. **Config without consumer** - a setting, env var, or flag added that nothing reads.
8. **Missing the paired render** - an .md deliverable with no .html sibling, where the house
   default calls for one.

### Step 3 - Prove function (Gate 3: LEVEL)

Take the **claims list** from the ledger. Every `!`-marked absolute claim gets tested first -
those are the highest-risk statements in the session.

For each claim, execute the cheapest real proof and record the receipt:

| Claim shape | Required receipt |
|---|---|
| "tests pass" | Run them. Paste the summary line + exit code. |
| "it compiles" / "typechecks" | Run it. Exit code. |
| "deployed" / "live" | Fetch it. **Inspect the body**, not the status code. Confirm the change is present. |
| "the script works" | Run it (dry-run/`--help` at minimum). Non-zero exit = FAIL. |
| "the job is scheduled" | `launchctl list \| grep`, or read the plist. Confirm loaded, not just written. |
| "the file is created" | Read it. Confirm content, not existence. |
| "wired up" / "hooked up" | Trace the call path to a real caller. |
| "fixed" | Reproduce the original failure. It must now not happen. |
| anything else | Find a real proof, or mark **UNVERIFIED** and say why. |

Run proofs in parallel where independent. If a proof is genuinely impossible in this
environment (needs prod creds, needs a running Postgres, needs the user's approval), that is
**UNVERIFIED - blocked by X**, and X goes in the report as a named next action. Never
launder a blocked proof into a pass.

Then close the loop on the ask: re-read the charter and confirm the thing that now exists
is the thing that was requested - not an adjacent thing that satisfies the letter of it.

### Step 4 - Remediate (showrunner posture)

Do not hand the user a list of chores.

- **Reversible gaps** (wire an orphan, finish a doc, add a paired render, remove a dead stub,
  fix a broken path, correct a doc that describes unrendered code): **fix them now**, then
  re-verify and record the receipt.
- **Irreversible or outward-facing** (deletes, overwrites, git push, email, deploy, anything
  touching a client surface or money): verify intent against the charter, then **stop and
  present**. These are the user's lane.
- **Blocked** (needs credentials, a running service, a human decision): name the blocker and
  the single next action.

Re-run the affected proof after every fix. A fix without a fresh receipt is just another claim.

### Step 5 - Report

Write both files (paired render is the house default):

```
~/.claude/plumb/reports/YYYY-MM-DD-<session8>-plumb.md
~/.claude/plumb/reports/YYYY-MM-DD-<session8>-plumb.html
```

Use `report-template.html` in this skill directory. It carries the house tokens.

Append one receipt line to `~/.claude/plumb/ledger.jsonl`:

```json
{"ts":"","session":"","branch":"","charter":"","plumb":"TRUE|OFF","square":"COMPLETE|SHORT","level":"LEVEL|OUT","findings":0,"fixed":0,"unverified":0,"blocked":[]}
```

That file is the memory across runs. **Before finalizing, read the last 20 lines of it.** If
the same failure class has now appeared three times, that is a pattern, not an incident -
write a memory for it (2-4 lowercase greppable
`metadata.signatures` describing the *symptom*, not the rule), and say so in the report.

### Step 6 - Answer inline, BLUF

Print to chat, under ~40 lines:

```
PLUMB   TRUE / OFF-PLUMB     <one line: charter vs what got built>
SQUARE  COMPLETE / SHORT     <one line: what's missing>
LEVEL   LEVEL / OUT          <one line: what's proven, what isn't>

Fixed        <n>  - one line each
Needs the user  <n>  - one line each, with the call to make
Unverified   <n>  - one line each, with the blocker

Report: <path to .html>
```

Then stop. Do not restate the report body in chat.

---

## Verdict definitions

**Gate 1 - PLUMB**
- `TRUE` - all work traces to the charter or a sanctioned veer.
- `OFF-PLUMB` - one or more self-initiated veers or abandoned threads. List each with the
  turn it happened under and the turn text that failed to authorize it.

**Gate 2 - SQUARE**
- `COMPLETE` - charter and every veer finished, no orphans, no stubs in delivered paths.
- `SHORT` - list every open corner, each tied to the intent it belongs to.

**Gate 3 - LEVEL**
- `LEVEL` - every claim carries a receipt and the receipts pass.
- `OUT` - at least one claim is false or unprovable. Name it and quote the original claim.

A gate with any UNVERIFIED item cannot be reported as clean. Say `TRUE (2 unverified)`.

## Anti-patterns for this skill

- Reconstructing intent from memory instead of the transcript. The transcript is ground truth.
- Grading your own homework generously. When in doubt, the verdict is UNVERIFIED.
- Reporting a fix without re-running the proof.
- Burying a self-initiated veer because the work was good. Good unauthorized work is still drift.
- Committing or pushing to "close the loop". The human gate stays (`CLAUDE.md`, the user's lane).
- Padding the report. Findings with receipts, nothing else.

## Scaling

For a long session (>40 turns) or a multi-intent sweep, delegate Gate 3 proofs to parallel
subagents - one per claim cluster - each returning `{claim, receipt, verdict}`. Keep Gates 1
and 2 in the main context: they need the whole intent arc in one head.
