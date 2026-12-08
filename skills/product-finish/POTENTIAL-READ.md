# The Potential Read (how to look at almost-there work)

The distinctive job: see what a nearly finished build could be, name the load-bearing gap, and hand back three moves and a do-not-touch list. Not a flaw inventory. Derived from research/03-reading-potential.md (Connor and Irizarry, Spool, Catmull's Braintrust, Murch, TV notes, Nielsen severity, Kano, the FCPX 10.1 / Lightroom 7.2 / Things 3 / Linear / Figma cases); go there for the evidence.

Stanton's test of a good note: it says what is wrong, what is missing, what is not clear, what makes no sense, at a timely moment, without demanding a fix.

Two kinds of note, never confused:
- Finish note: objectively unfinished (missing state, broken convention, hot-path latency). Confidence 100 percent. Owner decides WHEN.
- Taste note: the critic's preference, with stated confidence. Owner decides WHETHER.

Two lenses: the first five minutes (can a new user find the primary task and complete it once, unassisted) and the hundredth time (does the daily user hesitate, wait, or guess anywhere on the hot path). A finished dense tool passes both; a promising one usually passes one.

Potential vs misconceived, before any read: can you write the model in one sentence, name the primary task, and point to one real user completing the loop unassisted? All three present: run the read. Any missing: write a scope note and stop. Do not finish a misconceived thing.

Rank gaps by touches-per-day times Nielsen severity (0 to 4). It is almost always a must-be that is missing, not a delighter (Kano). Murch: let go from the bottom of the list up.

---

### 8.1 The Potential Read: procedure

1. Establish intent. Get the one-sentence model and the primary task from the builder or infer it and state it back. Do not proceed until you can write it. (Zhuo, Connor and Irizarry.)
2. Confirm potential. Check the section 4 signals: coherent model, right primitives, a real user completing the loop. If any fails, write a scope note and stop; do not finish a misconceived thing.
3. Walk the hot path twice. Once as the first five minutes, once as the hundredth time. Record every point where you hesitate, guess, or wait. (Murch's two passes; the script-notes rule of two reads.)
4. Name what is working, specifically. Three items, with locations. This is not politeness; it is the map of what must be protected in step 8. (Spool, Wrapbook.)
5. Find the load-bearing gap. Of everything recorded in step 3, which single item, if fixed, would change the verdict from promising to finished? Rank by touches-per-day times Nielsen severity. It is almost always a must-be, not a delighter. (Kano, Nielsen, the FCPX case.)
6. Choose the three moves. The load-bearing gap plus the two next-highest items that share a root or a surface, so fixing them together is cheaper than apart. Each with location, observation, why, smallest move, time, type. Cap at three; anything else is a list. (TV notes.)
7. Sort the remainder. Taste notes go in their own section, clearly labeled, with the critic's confidence. The parking lot (off-path items) is named as such and not elaborated.
8. Write the do-not-touch list. What already works that the fixes must not disturb. Then compress the whole read to one sentence.

### 8.2 The note template

```
POTENTIAL READ: <product>, <build or date>

Model in one sentence:
<what it is, what the nouns and verbs are>

Primary task:
<from open to output, one line>

Verdict in one sentence:
<what is right, and the one reason it still reads unfinished>

WHAT IS WORKING
1. <location> <specific thing that works and why it matters>
2. ...
3. ...

THE LOAD-BEARING GAP
<location>. <observation: wrong / missing / unclear / nonsensical>.
<why this one: touches per day, severity, which lens it fails>.
<smallest move>. <time>. Finish.

THE THREE MOVES
1. <location>. <observation>. <why>. <smallest move>. <hour/day/week>. Finish.
2. ...
3. ...

TASTE NOTES FOR THE OWNER
- <location>. <what I would do>. <confidence>. Owner decides.
- ...

WHAT I WOULD NOT TOUCH
- <thing that works, and the fix above that could accidentally disturb it>
- ...

PARKED (off the primary path; not part of this finish)
- <one line each, no elaboration>
```

### 8.3 The do-not-touch doctrine (anti-churn)

Finishing work is the phase with the highest risk of breaking what already works, because the builder is tired, the changes are small, and small changes to shared surfaces propagate. Rules:

- Name what works before naming what does not, and treat that list as a constraint on every fix. A fix that improves the gap and degrades a working item is a net loss and gets reverted.
- Never rework a surface the user has already learned unless it is the load-bearing gap. Users pay a relearning tax on every change to a hot-path interaction; the finish should lower friction, not move it. Arc's core problem was asking users to relearn a daily tool.
- Do not add surface to fix a complaint. If the fix is a new panel, setting, mode, or toggle, it is probably not a finish move. Finish removes hesitation; it rarely adds choices.
- Do not restyle during finish. Color, type, and layout systems stay frozen unless a specific item fails contrast or a convention. Restyling is a new project wearing finish's clothes.
- Do not chase taste notes in a finish sprint. They are the owner's to take or leave, later.
- Respect deliberate omissions. If the builder left something out on purpose (iA Writer's missing toolbar), a note that asks for it back is a taste note at best and a misread at worst. Ask what was left out on purpose before writing anything.
- Murch's rule, transposed: let go from the bottom of the list up. When a fix forces a trade, sacrifice the low-ranked thing (a pixel of alignment, a secondary animation) to protect the high-ranked thing (the primary task, the emotional read of the hot path).

### 8.4 The twelve most common one-move finishes in dense creative tools

Compiled from the changelogs and reviews above. Each is a single, bounded move that repeatedly turned "promising" into "finished."

1. Give the work a home. A real project file or bundle, Save As, Open Recent, Reveal in Finder, export. (FCPX 10.1 Libraries.)
2. Make undo universal. Every mutation on the canvas or timeline is undoable, including selection-changing operations that users treat as edits.
3. Fill the empty state. The main surface, when empty, names what goes there and the action or shortcut that fills it. (NN/G guidelines.)
4. Show progress on every async action within 100 ms, and never let the UI look hung during import, render, or export. (Figma's HEIC loading states.)
5. Put shortcuts on the five most-touched actions and print them in the tooltip. (The "boring ones used 50 times a day.")
6. Add snap, cursor, and hover feedback to the drag interactions used hundreds of times per session: trim handles, playhead, resize, reorder. (Things 3's physicality; Linear's hover work.)
7. Fix focus: a visible ring on the focused control, Escape closes the topmost transient, Enter confirms, focus returns to origin after a modal. (Linear changelog entries.)
8. Make the non-default theme pass contrast on selected and disabled states, not just at rest. (Linear's light-theme board contrast fix.)
9. Coordinate motion: items that appear together animate together, backdrops fade correctly, nothing flickers on first paint. Kill any animation over 250 ms on the hot path. (Linear's sidebar and modal fixes.)
10. Remove the one thing competing with the primary task from the default view. Move it behind a shortcut or into a mode. (iA Writer, CapCut's default surface.)
11. Bring the secondary path to parity with the primary one so the tool stops feeling like two products. (Descript's video reaching audio's level; FCPX multicam audio matching video.)
12. Make the hot path fast. Profile the one control the user touches most and the one operation they wait on most, and fix nothing else until those are instant. (Lightroom 7.2; FCPX 10.1 "snappier"; Notion 2.0.)

If a read produces a load-bearing gap that is not on this list, check twice that it is a finish note and not a scope note.

---


## From stills and short recordings

### 6.1 What stills can judge

- Hierarchy and density: whether the primary task is visually primary, whether secondary controls are secondary.
- Convention compliance visible at rest: focus rings on the focused element, disabled states that look disabled, selected states that look selected, platform-standard placement of close, back, and primary action.
- State coverage, if the builder supplies the states: empty, loading, error, populated, overflow, long-text, narrow-width. Ask for these explicitly; a happy-path screenshot proves nothing about finish. Practitioner guidance puts real apps in an off-happy-path state roughly 30 percent of the time and notes these states are "usually less polished, less consistent, and less reviewed than the main flow" and "where product trust gets damaged fastest." (https://www.hypermatic.com/articles/pixelay-error-state-and-empty-state-qa-workflow-from-figma/ ; https://blog.vibecoder.me/empty-states-loading-states-error-states ; https://www.nngroup.com/articles/empty-state-interface-design/ )
- Copy: tone drift, jargon, labels that do not name the action.
- Alignment, spacing rhythm, type scale consistency, icon weight vs type weight.
- Contrast, including in the non-default theme if provided.

### 6.2 What stills cannot judge

- Timing and motion: whether animations fire together or flicker, whether a transition is 120 ms or 400 ms, whether a modal backdrop fades correctly. Linear's changelog shows these are real finish items; stills hide them entirely.
- Performance: latency on the hot path, scroll smoothness, import and export speed.
- Feel: drag physics, snap behavior, cursor changes, haptics, keyboard flow. The entire Things 3 finish is invisible in a screenshot.
- Recovery: what undo does, what happens on failure, whether unsaved work is guarded.
- Persistence: whether the same papercut recurs on every item or once.

A short recording recovers some of this (motion, latency, drag) and none of the recovery or persistence unless the builder deliberately performs those paths. Async video tools can carry "voice, pacing, and context" but a viewer "has to scrub or replay it to find one step." (https://www.loom.com/design-brief ; https://snagitpro.com/snagit-vs-loom/ )

### 6.3 Questions to ask the builder when the app cannot be run

1. What is the primary task, in one sentence, and what is the input and output?
2. Show the primary task end to end in one recording, unassisted, at real speed, including the first second after launch.
3. Show every state of the main surface: empty, loading, one item, many items, error, offline if applicable, narrow window.
4. What does undo do here? What happens if I close the window mid-task?
5. Which control do you touch the most in a real session? Show ten seconds of using it.
6. Which platform conventions did you deliberately break, and why?
7. What is on your own known-issues list? (If it clusters, the work is close.)
8. What did you leave out on purpose?

### 6.4 The two lenses

First five minutes. Microsoft Design and others treat the first five minutes as decisive: judgment forms early and rarely changes, and the target is a first win, not a tour. "Users don't need the product explained to them. They need the product to help them take one small step and then show them why that step mattered." (https://microsoft.design/articles/designing-the-first-five-minutes/ ; https://www.robleto.com/posts/your-product-doesnt-need-a-tour-it-needs-a-first-win ; https://tpgblog.com/2026/02/19/the-first-five-minutes-decide-everything-how-product-leaders-build-confidence-systems-for-early-experience/ ) Reviewer verdicts on Raycast vs Alfred and CapCut vs Premiere were decided here.

The hundredth time. The other lens is the user who has done this a hundred times today. Here the finish is shortcut coverage on the boring actions, snap and cursor feedback, zero-latency on the hot control, and consistency so the hand does not have to look. The keyboard literature's "boring ones used 50 times a day" is the target. (https://developers.front-commerce.com/blog/reduce-friction-by-rediscovering-your-keyboard/ )

A finished dense tool passes both lenses. A promising one usually passes exactly one. Name which.

---

