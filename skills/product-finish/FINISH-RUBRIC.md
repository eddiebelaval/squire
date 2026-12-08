# Finish Rubric (the bar)

Ten axes, 0 to 4 each, 40 total. Pass = 32 or higher AND no axis below 3. The "no axis below 3" clause outranks the total: a 4 on visuals with a 1 on undo is a demo, not a product. Derived from research/02-finish-literature.md (Apple HIG, Nielsen, Material 3, Linear, Shape Up, Microsoft bug bar); go there for sources and anchors in full.

House overrides: Axis 7 (visual system) is graded WITH iris and the project DESIGN.md, never against it. Axis 10 "light appearance complete" reads as "the sanctioned appearance is complete"; the portfolio ships light, Darkroom is the one dark exception, and neither is this skill's call.

---

Ten axes, scored 0 to 4. Anchor descriptions per score. Pass bar defined after the table.

**Axis 1. State coverage**
- 0: Only the happy path exists.
- 1: Errors caught but shown generically; no empty states.
- 2: Empty, loading, and error states exist on primary screens; secondary screens fall through.
- 3: All states in section 11 designed on every screen; long operations have progress and cancel.
- 4: States are indistinguishable in quality from the happy path; missing media, conflict, and offline each have a designed recovery path.

**Axis 2. Undo, reversibility, safety**
- 0: No undo.
- 1: Undo covers text edits only.
- 2: Multi-level undo covers most edits; a few operations are silently non-undoable.
- 3: Every mutating action is undoable and named ("Undo Move Clip"); destructive actions confirm with named objects and verb buttons.
- 4: Undo depth is effectively unlimited per session, survives across panels, and confirmations exist only where undo is impossible.

**Axis 3. Input completeness (keyboard, pointer, drag)**
- 0: Mouse only; no shortcuts beyond platform defaults.
- 1: Shortcuts exist but are undocumented in menus; Tab order is arbitrary.
- 2: Every command has a menu item and shortcut; Escape and Return behave correctly in dialogs.
- 3: Full Keyboard Access works end to end; drag has ghosts, targets, insertion indicators, and cancel; cursors change at every affordance.
- 4: Expert path (keys) and novice path (menus, drag) are equally complete; snapping, modifiers, and multi-select behave per platform convention.

**Axis 4. Feedback and responsiveness**
- 0: Actions have no acknowledgment; UI freezes during work.
- 1: Spinners appear but without text; some work blocks the main thread.
- 2: Input acknowledged under 100 ms; long work runs off-thread with a spinner and label.
- 3: Determinate progress with step or time estimate over 10 s; scrubbing holds 60 fps or degrades gracefully; optimistic updates for the user's own edits.
- 4: Sub-50 ms feel on routine actions; no perceptible hitch anywhere in the core loop.

**Axis 5. Motion discipline**
- 0: No hover, press, or focus states.
- 1: Hover exists, press and focus do not; animations are arbitrary lengths.
- 2: All four interaction states exist; durations under 300 ms; enter and exit differ.
- 3: High-frequency and keyboard-initiated actions do not animate; Reduce Motion honored.
- 4: Motion exists only where it explains a spatial change; nothing else moves.

**Axis 6. Copy and microcopy**
- 0: Placeholder text present; generic errors.
- 1: Real copy, inconsistent case, OK/Yes/No buttons.
- 2: Platform case rules followed; verb buttons; ellipsis correct.
- 3: Errors say what happened and what to do; empty states teach; one term per concept.
- 4: Copy reads as one author; every alert title and its buttons form call and response; localized strings fit.

**Axis 7. Visual system consistency**
- 0: Ad hoc spacing, type, color, radius.
- 1: A design system exists but is applied unevenly.
- 2: One type scale, one spacing scale, one accent, one icon family, on all primary screens.
- 3: Baselines aligned, radii concentric, control heights uniform, elevation levels fixed, optical adjustments made.
- 4: A reviewer cannot find a pixel that argues with another pixel.

**Axis 8. Defaults and persistence**
- 0: Factory state on every launch.
- 1: Window frame restored; nothing else.
- 2: Window, panels, last document, and last export settings restored.
- 3: Every dialog remembers its last choice; layouts saved and named; zero required setup.
- 4: A new user is productive in one minute and a returning user resumes exactly where they left off.

**Axis 9. Platform conformance (macOS)**
- 0: Web page in a window: no menu bar items, no standard shortcuts, wrong dialog button order.
- 1: Menu bar present but incomplete; some standard items missing.
- 2: Menu bar complete; standard shortcuts; sheets and alerts follow button order and Escape mapping.
- 3: Toolbar customizable with overflow, sidebar collapsible, inspector trailing, state restoration, drag and drop to and from other apps.
- 4: Indistinguishable from a first-party Mac app in convention; differs only where it has a reason.

**Axis 10. Accessibility and adaptation**
- 0: No labels on icon buttons; contrast unchecked.
- 1: Contrast 4.5:1 on text; some labels.
- 2: All controls labeled; focus visible at 3:1; both appearances complete (or one deliberately).
- 3: Screen reader can complete the core task; increased contrast honored; 200 percent text does not clip; localization width survives.
- 4: Accessibility is part of the design language, not a layer added after.

**Scoring.** Maximum 40.
- Finished: total 32 or higher AND no axis below 3.
- Almost there: total 26 to 31, or any single axis at 2 with the rest at 3 or above. Name the axes at 2; that list is the last ten percent.
- Not finished: total under 26, or any axis at 0 or 1.

The "no axis below 3" clause matters more than the total. A tool with a 4 on visual system and a 1 on undo is not finished; it is a demo.

---


# State Coverage Checklist

Run per screen or per document-level surface. Every row needs a designed answer, not just a non-crash.

Data
- [ ] Empty: no items yet. Copy teaches, one primary action, decorative UI hidden.
- [ ] First run: no setup wall; permissions asked in context with a reason.
- [ ] Zero results after filter or search. Query echoed, field editable, suggestions offered.
- [ ] One item (singular grammar, no plural "1 items").
- [ ] Many items (thousands): virtualized, sortable, no jank.
- [ ] Oversized single item: long name truncates mid-string with tooltip; huge file gets progress.
- [ ] Stale: age shown, refresh does not jump scroll or steal selection.
- [ ] Conflict: two writers; Revert / Save Anyway / Save As with the difference visible.
- [ ] Missing media or broken reference: named, placeholder in place, Relink action, rest still editable.

Time
- [ ] Under 1 s: no indicator.
- [ ] 1-10 s: spinner with a label naming the work.
- [ ] Over 10 s: determinate bar or step count, time estimate, cancel, UI stays live.
- [ ] Background job complete: unobtrusive notice with a next action (Reveal in Finder, Open).
- [ ] Slow or absent network: local work continues; sync indicator; optimistic edits reconcile or roll back visibly.

Errors
- [ ] Recoverable error: what happened, what to do, near the source, input preserved.
- [ ] Unrecoverable error: apology, save-what-we-can, path to report.
- [ ] Validation: shown on blur or submit, not on first keystroke; field-level, not only a banner.
- [ ] Permission denied: explain the consequence and a path to System Settings.

Editing safety
- [ ] Undo and redo for every mutating action, named per operation.
- [ ] Unsaved changes on close, quit, and document switch; Escape cancels.
- [ ] Destructive confirmation only where undo is impossible; object named; verb buttons; Cancel default.
- [ ] Autosave and versions where the document model allows.

Layout
- [ ] Minimum window size: core task still possible; toolbar overflows; sidebars collapse; nothing clips.
- [ ] Maximum and full screen: content scales, not stretched chrome.
- [ ] Live resize: contents visible throughout.
- [ ] Multi-monitor: windows and panels never restore off-screen.
- [ ] Panel resize: handles have cursors and minimums.

Input
- [ ] Keyboard-only path for every task; Tab order follows visual order; focus visible.
- [ ] Every command in the menu bar with its shortcut.
- [ ] Drag: ghost, target highlight, insertion indicator, copy badge, Escape cancels, auto-scroll on source.
- [ ] Cursor changes at every draggable edge and over every draggable object.
- [ ] Multi-select behaves per platform (Shift range, Command toggle).

Appearance
- [ ] Light appearance complete. Dark complete or explicitly out of scope with a reason.
- [ ] Increased contrast honored.
- [ ] Reduce Motion honored.
- [ ] 200 percent text and larger system text: no clipping or overlap.
- [ ] Localization: German-length strings fit every button, tab, and menu item.
- [ ] Screen reader: labels on every control, progress announced, canvas model exposed.
- [ ] Contrast: 4.5:1 body text, 3:1 large text and control boundaries, 3:1 focus ring.

Output
- [ ] Export or print: settings remembered, progress shown, destination revealed at the end, no on-screen chrome in the result.

---

# Tells, ordered by how cheaply each is fixed

Cost bands are rough engineering effort for a mature codebase. Fix from the top; the cheap ones are also the ones a reviewer sees first.

**Under an hour each**
1. Three periods instead of the ellipsis character.
2. Trailing periods on buttons; missing periods on sentence-length errors.
3. OK / Yes / No buttons where a verb exists.
4. Title case and sentence case mixed in one dialog.
5. Ellipsis missing on a dialog-opening command or present on an immediate one.
6. Contextual menu shows shortcuts.
7. "Undo" without the operation name (where the undo stack already knows it).
8. Placeholder strings and TODO copy.
9. Singular/plural grammar ("1 items").
10. One off-family icon swapped for the in-family one.
11. Hard-coded color replaced with the token.
12. One margin off the spacing scale.
13. Missing tooltip on an icon-only button.
14. Missing accessibility label on an icon-only button.
15. Focus ring shows on mouse click (switch to focus-visible).
16. Cursor not set at a resize edge or over a draggable object.

**Half a day each**
17. Missing hover, pressed, or disabled state on a component class.
18. Baseline misalignment between icon and label across a component.
19. Non-concentric nested radius.
20. Mixed control heights in a row.
21. Spinner with no label; spinner running past 10 s (add a label and a step count).
22. Generic error text on a specific failure (write the real message).
23. Zero-results view (add the copy, echo the query, add suggestions).
24. Empty state on a single screen (copy, action, hide decorative UI).
25. Enter and exit animations with the same duration; any routine animation over 300 ms.
26. Animation on a keyboard-triggered surface (remove it).
27. Reduce Motion ignored (add the media query or the system check).
28. Text clipping without ellipsis or tooltip.
29. Escape does not cancel a dialog; Return commits the wrong thing.
30. Tab order jumps (reorder the DOM or set the focus chain).
31. Contrast under threshold on a text style or control border.
32. Dialog forgets its last choice (persist the fields).
33. Two words for one concept (pick one, grep, replace).

**One to three days each**
34. Empty states across every screen.
35. Drop target highlighting and insertion indicators on a list or timeline.
36. Drag ghost that tracks the pointer with correct sizing and a count badge.
37. Window and panel frame restoration, including multi-monitor sanity.
38. Minimum window size handling: toolbar overflow, sidebar collapse, panel scroll.
39. Complete menu bar with every command and shortcut.
40. Unsaved-changes sheet on close, quit, and switch.
41. Determinate progress with cancel for one long operation.
42. Missing-media placeholder with Relink flow.
43. Localization width pass: flexible buttons and tabs, German string test.
44. 200 percent text pass.
45. Light or dark appearance completion on a surface with missed tokens.
46. Confirmation audit: remove confirmations on undoable actions; add named-object confirmations on irreversible ones.

**A week or more each**
47. Undo coverage for a category of actions that was never undoable (drags, property edits, reorders).
48. Moving a blocking operation (export, import, index) off the main thread with progress and cancel.
49. 60 fps scrubbing with proxy or keyframe fallback.
50. Optimistic UI with reconcile and visible rollback for networked edits.
51. Conflict detection and resolution UI for multi-writer documents.
52. Screen reader path through a custom canvas or timeline.
53. Increased-contrast theme generation (Linear's contrast-input approach).
54. Saved, named workspace layouts with reset.

Reading the list: if a product has more than ten items open in the first two bands, it is not almost there; the pass has not been done. If it has only items in the last band open, it is almost there, and the last ten percent has a name.

---

