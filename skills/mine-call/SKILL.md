---
name: mine-call
description: Mine a call or meeting transcript for everything gained. Fans out parallel analytical lenses (commitments, product/scope, messaging, workflow intel, objections/risks, eval inputs, strategic), then synthesizes one clean "Everything We Gained" doc. Use after any client/sales/partner call when the user feeds a transcript.
---

# /mine-call — extract everything gained from a call

The user feeds a transcript (pasted text, or a file path). Turn it into a high-signal
"Everything We Gained" debrief by running a multi-agent fan-out, never a single read-through.

## Process

1. **Capture the transcript to a file.**
   - If the user gave a file path, use it.
   - If they pasted text, write it verbatim to a dated markdown file. Put it in the relevant
     engagement's private/gitignored dir if one is obvious from context; otherwise
     `~/.claude/call-mines/<YYYY-MM-DD>-<slug>/transcript.md`.
   - Add a short header noting the event, date, and who the speakers are (best effort).

2. **Run the fan-out workflow** (the script below) via the Workflow tool, passing
   `args = { transcriptPath, context }` where `context` is a one-line note on the call
   (who, what, when). The workflow runs 7 lenses in parallel, then synthesizes.

3. **Write the result** to `everything-we-gained.md` next to the transcript, and present
   the BLUF + the strongest 3-5 findings + the file path. Offer to turn the "Immediate
   actions" into tracked tasks.

## When NOT to fan out
Short/trivial transcripts (a 2-minute scheduling call) don't need 7 agents — just summarize inline.

## The workflow script

Invoke Workflow with this script and `args = { transcriptPath: "<path>", context: "<one-liner>" }`:

```js
export const meta = {
  name: 'mine-call',
  description: 'Mine a call transcript across lenses for everything gained, then synthesize',
  phases: [
    { title: 'Lenses', detail: 'seven parallel extractions over the transcript' },
    { title: 'Synthesize', detail: 'weave into one Everything We Gained doc' },
  ],
}

const PATH = args.transcriptPath
const CONTEXT = args.context || ''

const LENSES = [
  { key: 'commitments',   title: 'Commitments & next steps',
    ask: 'Every commitment, action item, and next step from BOTH sides. Who owns each, any date or deadline, and what unblocks it.' },
  { key: 'product_scope', title: 'Product & scope',
    ask: 'Every capability, feature, or scope the client defined, requested, or implied, including future phases. State the next build in their own terms.' },
  { key: 'messaging',     title: 'Messaging: what landed, their words',
    ask: 'What resonated and what fell flat. Quote the exact words, phrases, metaphors, and objections the client used, so we can reuse or address them. Moments of delight and of confusion.' },
  { key: 'workflow_intel',title: 'Workflow intel',
    ask: 'Concrete facts about how the client actually operates: tools, triggers, people, inboxes, processes, edge cases, systems they depend on. The raw operational intel to build against.' },
  { key: 'objections',    title: 'Objections, dependencies & risks',
    ask: 'Concerns, objections, hesitations, dependencies, and risks raised or implied. Anything that could slow adoption, break, or bite later.' },
  { key: 'eval_inputs',   title: 'Eval inputs (the bar)',
    ask: 'Anything that defines success or the bar: what "better" or "good" means to them, their gold standard, how they will judge it. This feeds an eval / quality measure.' },
  { key: 'strategic',     title: 'Strategic & productization',
    ask: 'Bigger-picture implications: what reuses for other clients or deals, pricing or scope signals, relationship and trust dynamics, competitive or market intel, opportunities beyond the immediate ask.' },
]

phase('Lenses')
const sections = await parallel(LENSES.map((l) => () =>
  agent(
    `Read the transcript at ${PATH}. Context: ${CONTEXT}\n\n` +
    `Your single lens: ${l.ask}\n\n` +
    `Return a focused markdown section that begins exactly with "## ${l.title}". ` +
    `List concrete findings as bullets; for each, add a short "-> so what" implication. ` +
    `Quote the speaker's own words where it matters. Only include what is actually supported by the transcript; invent nothing. If the lens finds little, say so briefly.`,
    { label: l.key, phase: 'Lenses' }
  )
))

phase('Synthesize')
const body = sections.filter(Boolean).join('\n\n---\n\n')
const doc = await agent(
  `You are synthesizing a call-mining pass. Below are seven lens extractions of one transcript.\n\n` +
  `${body}\n\n` +
  `Weave them into ONE clean, scannable markdown document titled "# Everything We Gained". ` +
  `Open with a 3-bullet BLUF (the single biggest win, the strongest buy signal, the most important new scope). ` +
  `Then the strongest sections, deduped across lenses, high-signal only. ` +
  `End with "## Immediate actions" as a checklist with owners. Keep it tight; cut filler.`,
  { label: 'synthesis', phase: 'Synthesize' }
)
return doc
```

## After the run
Save the returned doc, show the BLUF, and offer `/schedule` only if a dated obligation surfaced. Otherwise offer to convert "Immediate actions" into tracked tasks.
