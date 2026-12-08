# /triad-build — Director/Builder as a closed loop

Run a scoped feature build through a three-agent triad. The reviewer is BLIND to the
implementer's notes — it diffs the spec against the actual `git diff`, so a builder's
green self-report can never be the thing that ships. This is the structural fix for
"format/scope misses keep reaching me."

**Arguments:** `$ARGUMENTS` — a spec file path (`.md`/`.txt`/`.json`/`.yaml`) or, if none
is given, the feature the user just described in chat.

---

## What it does

1. **IMPLEMENTER** writes the code + tests to the spec exactly (scope discipline is graded;
   building more than asked is a defect). Runs the tests. Does NOT commit.
2. **REVIEWER** sees ONLY the spec + `git diff` — never the implementer's summary. Returns
   `APPROVE` or `REWRITE` with quantified objections, and explicitly checks:
   - **scope creep** — did we build more than the spec asked?
   - **redundancy** — does this duplicate functionality already in the repo?
3. Implementer/Reviewer **loop until APPROVE, max 3 rounds**.
4. **BREAKER** attacks the approved change: empty inputs, edge cases, concurrent access,
   permission-denied, malformed input. Returns `HOLDS` or `CRACKED`.

## How to run it

Invoke the deterministic workflow (the loop + blind-reviewer guarantee live in the script,
not in model discretion):

```
Workflow({ name: 'triad-build', args: { spec: '<spec-file-path>' } })
```

If the user gave a spec inline instead of a file, pass it as text:

```
Workflow({ name: 'triad-build', args: { text: '<the spec>' } })
```

When there is no spec yet, write one first (a short `SPEC.md`: goal, acceptance criteria,
explicit out-of-scope list) so the blind reviewer has a real yardstick — a vague spec makes
the scope-creep check toothless.

## After it returns

Show the user the **full reviewer transcript** — every round's verdict, scope-creep and
redundancy findings, and each quantified objection — so they can see what the blind pass
caught that a self-report would have waved through. Then the breaker's verdict. Then the
outcome: `SHIP`, `APPROVED-BUT-CRACKED` (fix the breaker's must-fix first), or
`MAX-ROUNDS-NO-APPROVE` (the head model takes over — 2-3 failed rounds is the Director/Builder
"Claude takes over" line).

Keep the human gate: this loop builds and reviews, it does not commit, push, or deploy.
