# 02. The Finish Literature: What "Done" Means in Dense Desktop Software

Research reference for the `product-finish` skill. Compiled 2026-09-06.

Scope: desktop creative tools and dense professional UIs, macOS first. The question the skill has to answer is "is this finished, or almost there, and what exactly is the last ten percent?" This document gathers what the platform vendors, the craft-focused product teams, and the HCI research actually say, then compresses it into a rubric, a state checklist, and a tells list ordered by repair cost.

Sourcing note. Apple's current HIG pages render client-side and could not be fetched as text. Where a quote is needed, it comes from the archived Apple Human Interface Guidelines (Leopard era, mirrored at leopard-adc.pepas.com), which is still the clearest statement of the Mac conventions and has not been contradicted by the current HIG. Current HIG URLs are given so a reader can verify against the live document.

---

## 1. The polish literature

### 1.1 Platform vendors

**Apple HIG (macOS).** The Mac conventions that matter for finish:

- Menu bar is mandatory and is the primary discovery mechanism. "Every Mac app must have a menu bar." Users who cannot find a feature look there before anywhere else. (https://developer.apple.com/design/human-interface-guidelines/menus)
- Toolbars: frequent items in the center, user-rearrangeable, auto-collapsing into an Overflow menu when the window shrinks. Trailing end holds items that must remain available, inspector toggles, an optional search field. (https://developer.apple.com/design/human-interface-guidelines/toolbars)
- Sidebars sit on the leading edge and are collapsible via a toolbar button or a shortcut. Inspectors sit on the trailing edge.
- Drag and drop is a platform contract, not a feature. "Users should be able to drag any content from any window to any other window that accepts the content's type." Dragged items are translucent. "Your application highlights the destination region as soon as the pointer enters it and removes the highlighting when the pointer leaves the region." Text gets a vertical insertion bar; lists get a horizontal one. Same-container drag is a move, cross-container is a copy, Option forces copy. "Use cursors to indicate what result letting go of the mouse will have," including the poof cursor for items that will vanish. Auto-scroll only the frontmost source window. (archived HIG: https://leopard-adc.pepas.com/documentation/UserExperience/Conceptual/AppleHIGuidelines/XHIGDragDrop/XHIGDragDrop.html; current: https://developer.apple.com/design/human-interface-guidelines/drag-and-drop)
- Undo names the operation. "If the user has just input some text, the command could read Undo Typing; if the user has chosen the Paste command, the Undo command should read Undo Paste." Same for Redo. The current HIG frames undo as what lets people "explore and experiment safely as they learn a new interface." (https://leopard-adc.pepas.com/documentation/UserExperience/Conceptual/AppleHIGuidelines/XHIGMenus/XHIGMenus.html; https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
- Menus: title-style capitalization; ellipsis means more input is required; disabled items are dimmed, never removed ("the item should appear dimmed (gray) in the menu"); menu titles stay enabled even when every item is disabled so users can inspect what exists; toggles must be unambiguous (Show Ruler / Hide Ruler, or a checkmark, never a label that could read either way); "logically grouping menu items is the most important aspect of arranging your menus." Contextual menus do not display shortcuts. Option-revealed alternates are allowed only if the default command is available elsewhere and only a single modifier is required.
- Windows: "If a user changes a window's initial size or location, maintain the user's choices the next time the associated file or window opens," restoring only if the display configuration can still fit it. First new window opens centered on the menu bar display, later ones cascade to the lower right. "The initial position of a window should always be contained on a single screen." App defines min and max sizes. During resize, "the actual window contents are displayed at all times." Sheets for document-specific dialogs; app-modal dialogs when several windows are affected. (https://leopard-adc.pepas.com/documentation/UserExperience/Conceptual/AppleHIGuidelines/XHIGWindows/XHIGWindows.html; https://developer.apple.com/design/human-interface-guidelines/windows)
- Dialog keys: "Always map the keyboard shortcut Command-period and the Esc (Escape) key to the Cancel button." Action button is rightmost, Cancel to its left, destructive options at least 24 px away from the safe buttons. Do not set a default button if Return also commits text fields.
- Alerts with a destructive action: provide Cancel and make Cancel the bold default. Use verbs that name the action, not Yes/No. WWDC17 "Writing Great Alerts" is the canonical talk. (https://developer.apple.com/videos/play/wwdc2017/813/; https://developer.apple.com/design/human-interface-guidelines/alerts)
- State restoration is a first-class expectation. macOS saves window size and position on quit and reopens them; SwiftUI restores automatically and the developer must opt out. (https://developer.apple.com/documentation/swiftui/customizing-window-styles-and-state-restoration-behavior-in-macos)
- Loading: "the best content-loading experience finishes before people become aware of it." Progress indicators exist to prove the app is not stalled. (https://developer.apple.com/design/human-interface-guidelines/loading; https://developer.apple.com/design/human-interface-guidelines/progress-indicators)
- Motion: "gratuitous or excessive animation can distract people or make them feel disconnected." When Reduce Motion is on, "minimize or eliminate animations." Never make motion the only carrier of information. (https://developer.apple.com/design/human-interface-guidelines/motion)
- Pointer: the pointer changes shape to signal what will happen. I-beam over text, pointing hand over links, resize arrows at edges, poof for deletion. (https://developer.apple.com/design/human-interface-guidelines/pointing-devices)
- Full Keyboard Access: Space activates the focused control; arrows move within a control; Escape cancels dialogs and dismisses pop-up menus. (https://developer.apple.com/library/archive/documentation/Accessibility/Conceptual/AccessibilityMacOSX/OSXAXKeyboardShortcuts.html)

**Microsoft Fluent / Windows writing style.** The clearest public statement of a modern copy voice: "Be warm and relaxed," "Be ready to lend a hand," "Be crisp and clear." Sentence case for everything. Buttons "should be a couple short words" and name an action ("Install now," "Share"). No periods on buttons, labels, checkboxes; periods on full sentences in tooltips, errors, dialogs. Errors "don't blame the user," tell them what went wrong, what happens next, and a realistic fix. The dialog title and its buttons must read as "call and response." The worked example: "We couldn't upload the picture. If this happens again, try restarting the app. But don't worry, your picture will be waiting when you come back." (https://learn.microsoft.com/en-us/windows/apps/design/style/writing-style)

**Material Design 3.** The most complete public motion token set. Durations: short1 50 ms, short2 100, short3 150, short4 200; medium1 250, medium2 300, medium3 350, medium4 400; long1 450 through long4 600; extra-long 700 to 1000. Easings: emphasized (0.2, 0, 0, 1) as default, emphasized-decelerate (0.05, 0.7, 0.1, 1) for entering, emphasized-accelerate (0.3, 0, 0.8, 0.15) for exiting; standard set for utilitarian transitions; linear only for loops. Rule: enter decelerates, exit accelerates. (https://m3.material.io/styles/motion/easing-and-duration/tokens-specs; token values via https://github.com/aldefy/compose-skill/blob/master/skills/compose-expert/references/material3-motion.md)

### 1.2 Practitioners

**Refactoring UI (Wathan and Schoger).** The book is a system for making unfinished-looking UI look finished, and its rules are directly testable:
- Constrain everything to scales: spacing (start at 16 px, non-linear, no two steps closer than about 25 percent), type (handcrafted, avoid fractional modular ratios), weights (two are enough: 400-500 and 600-700), shadows (five levels), radius (pick one and hold it), color (8-10 greys, a primary, 2-5 accents; "you can't build anything with five hex codes").
- "Start with too much white space, then remove." Space inside a group must be smaller than space around it.
- Hierarchy from size, weight, and color, not from borders. Replace borders with shadow, background shift, or spacing.
- Line length 45-75 characters. Right-align numbers. Line height inversely proportional to size.
- Two-part shadows (tight dark plus soft wide) read as real elevation. Light comes from above.
- Empty states are a first-class design surface: "prioritize over afterthought," give them an illustration and one prominent call to action, and hide filters and tabs that have nothing to filter.
- Design in grayscale first, add color last. "Start with the feature, not the layout." (notes: https://maibuith.com/notes/refactoring-ui; https://medium.com/design-bootcamp/top-20-key-points-from-refactoring-ui-by-adam-wathan-steve-schoger-d81042ac9802)

**Linear.** Karri Saarinen's 10 rules, published by Figma: commit to quality at leadership level; small teams; no handoffs; treat specs "as the baseline, not the finish line"; "Quality isn't binary, it's about continuously refining a product to meet a standard"; strong opinions; "reduce scope to increase quality"; values over process; do not use data as a crutch. (https://www.figma.com/blog/karri-saarinens-10-rules-for-crafting-products-that-stand-out/) The redesign write-up shows what the last ten percent literally consisted of: weeks spent "aligning labels, icons, and buttons, both vertically and horizontally in the sidebar and tabs," which "isn't something you'll immediately see but rather something that you'll feel after a few minutes." They moved to LCH so equal lightness reads equally light, collapsed 98 theme variables to three inputs (base, accent, contrast), defined five elevation layers (background, foreground, panel, dialog, modal), and darkened neutral text and icons for contrast. (https://linear.app/now/how-we-redesigned-the-linear-ui) The Linear Method's framing: "a lost art of building true quality software," with "scope projects down" and "launch and keep launching" as the operating principles. (https://linear.app/method)

**Superhuman.** Speed as the product. The 100 ms rule comes from Paul Buchheit: 100 ms is "the threshold where interactions feel instantaneous." Superhuman targets under 50 ms and reports a renderer that paints an email in 1-2 frames (under 32 ms). Techniques: local database, prefetch and prerender likely-next threads, minimal animation, keyboard-first. (https://blog.superhuman.com/superhuman-is-built-for-speed/)

**Raycast.** Three principles: fast, simple, delightful, "in every corner." The icon refresh followed "the same rules for stroke width and corner radii" to produce a set that is "balanced" and "timeless." The 2.0 technical deep dive says the hard part "wasn't making Raycast run, the hard part was making it feel right," with layered shadows borrowed from macOS window chrome. (https://www.raycast.com/blog/a-fresh-look-and-feel; https://www.raycast.com/blog/a-technical-deep-dive-into-the-new-raycast)

**Basecamp / 37signals.** Getting Real: "Done!" (make the call, decisions are temporary), "Make Opinionated Software," "Start With No," "Copywriting is Interface Design," "It's a Problem When It's a Problem" (Basecamp shipped without billing and built it in the 30-day gap). (https://basecamp.com/gettingreal; https://basecamp.com/gettingreal/04.3-its-a-problem-when-its-a-problem) Shape Up: "done means deployed." QA "can limit their attention to edge cases because the designers and programmers take responsibility for the basic quality of their work." Ship by comparing "down to baseline," the customer's current reality, not up to an imagined ideal. Scope hammering: "Could we ship without this?" (https://basecamp.com/shapeup/3.5-chapter-14)

**Stripe.** Error messages treated as a product: API errors link to the doc that fixes them. Operational excellence defined as "systematically keeping our promises to users." Culture of writing and "engineerication" (the CTO joining a team to ship). (https://newsletter.pragmaticengineer.com/p/stripe; https://newsletter.pragmaticengineer.com/p/stripe-part-2)

**Figma.** Quality expressed as frame budgets: scrolling comments improved 3x, dragging from 30 to 60 fps, hitches from 120 ms to 30 ms; "validating optimization ideas with runs on real hardware." (https://www.figma.com/blog/improving-scrolling-comments-in-figma/; https://www.figma.com/blog/keeping-figma-fast/)

**Rauno Freiberg, "Invisible Details of Interaction Design."** High-frequency surfaces should not animate: command menus, macOS context menus, and the app switcher all appear instantly because they are used hundreds of times a day. Destructive gestures require completion, lightweight ones trigger on distance. Pinch scaling applies immediately, then animates past threshold. Selected items blink the accent color before fading so the user sees the click land. (https://rauno.me/craft/interaction-design)

**Emil Kowalski, "You Don't Need Animations."** "UI animations should generally stay under 300ms." A 180 ms dropdown reads as responsive; 400 ms reads as slow. Keyboard-initiated actions should never animate because "an animation would make them feel slow, delayed, and disconnected." Once one tooltip is open, siblings open with "no delay and no animation." (https://emilkowal.ski/ui/you-dont-need-animations)

**Julie Zhuo.** The product critique method: what is the user journey to get here, first-use vs weeks-after, and the explicit call to "make a separate, intentional decision about what the bar is for full launch when it comes to polish." (https://medium.com/the-year-of-the-looking-glass/how-to-do-a-product-critique-98b657050638; https://medium.com/the-year-of-the-looking-glass/building-products-91aa93bea4bb)

**Things, Nova, Craft, Sketch.** Reviewers credit all four with the same quality: they behave like Mac apps. Things: "consistency in design and basic functionality" and custom sheets that still read as system UI. Nova: "familiar keyboard shortcuts, a real preferences pane, a functional sidebar" (MacStories). Craft: "a thoroughly native experience" that won Mac App of the Year. The common thread is that native conventions are the floor, and the finish is what sits on top. (https://www.macstories.net/reviews/nova-review-panics-code-editor-demonstrates-why-mac-like-design-matters/; https://www.macstories.net/reviews/craft-review-a-powerful-native-notes-and-collaboration-app/; https://medium.com/@jordanborth/an-ode-to-cultured-code-and-things-3-292e20112624)

### 1.3 Theory

- **Nielsen's 10 heuristics.** Visibility of system status; match to the real world; user control and freedom ("emergency exit"); consistency and standards; error prevention; recognition over recall; flexibility and efficiency; aesthetic and minimalist design; help users recognize, diagnose, recover from errors; help and documentation. (https://www.nngroup.com/articles/ten-usability-heuristics/)
- **Response time limits.** 0.1 s feels instantaneous; 1.0 s keeps flow of thought; 10 s is the attention limit and demands progress feedback. Unchanged since 1993. (https://www.nngroup.com/articles/response-times-3-important-limits/; https://www.nngroup.com/articles/powers-of-10-time-scales-in-ux/)
- **Doherty threshold.** Doherty and Thadhani, IBM Systems Journal 1982: productivity climbs sharply when system response is under 400 ms; neither party waits on the other. (https://lawsofux.com/doherty-threshold/)
- **RAIL.** Respond in 100 ms (50 ms of work), animate at 10 ms per frame (16 ms ceiling), idle in 50 ms chunks. 0-100 ms feels immediate, 100-1000 ms feels continuous, over 1 s loses focus, over 10 s abandons. (https://web.dev/articles/rail)
- **Shneiderman's direct manipulation.** Continuous representation of the object; physical actions instead of syntax; "rapid, incremental, reversible operations whose impact on the object of interest is immediately visible." (https://www.nngroup.com/articles/direct-manipulation/)
- **Bret Victor.** "Creators need an immediate connection to what they create. If you make a change, you need to see the effect of that immediately." The principle behind live scrubbing, live preview, and no-commit-required editing. (https://jamesclear.com/great-speeches/inventing-on-principle-by-bret-victor)
- **Norman.** Affordances, signifiers, mappings, feedback, constraints, conceptual model. "Discoverability and understanding" are the two tests. Feedback must be timely and proportionate. (https://uxmag.com/articles/understanding-don-normans-principles-of-interaction)
- **Fitts.** Time to hit a target rises with distance and falls with size. Screen edges and corners are infinitely deep targets. **Hick.** Decision time grows with the log of options. **Jakob's law.** Users expect your app to work like the ones they already use. (https://www.looppanel.com/blog/laws-of-ux)
- **Steve Jobs on finish.** "You're not going to use a piece of plywood on the back, even though it faces the wall and nobody will ever see it." The bar is the invisible side. (https://mickmel.substack.com/p/whats-on-the-back-of-your-cabinet)

---

## 2. Taxonomy of states a finished product handles

A finished product is one where every state below has been designed, not merely survived. For each: what the state is, what finished looks like, primary source.

1. **Empty (no data yet).** NN/G: a blank container "reduces confidence, damages discoverability, and slows task completion." A good empty state communicates status, teaches what belongs here, and offers the next action. Refactoring UI: hide filters and tabs that have nothing to act on. (https://www.nngroup.com/articles/empty-state-interface-design/)
2. **First run.** HIG onboarding: let people start immediately; no setup wizard; no tutorial wall; request permissions in context. Launch screens are not splash screens.
3. **Loading (short).** Under 1 s: no indicator (NN/G). 1-10 s: indeterminate spinner with a label. HIG: finish before people notice. (https://www.nngroup.com/articles/progress-indicators/)
4. **Skeletons.** Use with caution. Viget's 136-person study: spinner group rated wait fastest (2.41 s perceived), skeleton slowest (2.82 s), blank in between. Skeletons help only for very short waits in familiar layouts. (https://www.viget.com/articles/a-bone-to-pick-with-skeleton-screens)
5. **Long-running progress (over 10 s).** Determinate bar, step count ("Rendering 3 of 50"), a time estimate, text naming the work, cancel. Users wait about 3x longer with visible progress. Never freeze the UI thread.
6. **Error and recovery.** Say what happened, what to do, in plain words, near the source, preserving input. Never "An error occurred." Never codes alone. Never blame. (https://www.nngroup.com/articles/error-message-guidelines/)
7. **Offline / missing media.** Show the placeholder in place, name the missing file, offer Relink or Locate, keep the rest of the document editable. Clip thumbnails go to a distinct missing-media treatment, not a broken image.
8. **Permission prompts.** Ask at the moment of need, with a purpose string that says why, and a graceful path if denied (Camera, Photos, Files, Screen Recording on macOS).
9. **Destructive confirmations.** Reserve for irreversible actions; prefer undo. Name the object ("Delete 'Interview cut 3'?"), use verb buttons ("Delete" / "Keep"), bold Cancel as default. Over-asking trains reflexive clicks: "If you cry wolf too many times, people will stop paying attention." (https://www.nngroup.com/articles/confirmation-dialog/)
10. **Undo/redo depth and coverage.** Multi-level, named per operation, covers every mutating action including drag, resize, property edits, and reordering. Undo is the real safety net; confirmations are the backup.
11. **Unsaved changes.** Autosave with versions where the platform supports it; otherwise a sheet on close with Save / Don't Save / Cancel and Escape mapped to Cancel. Title bar shows edited state.
12. **Conflict.** Another writer changed the file: offer Revert, Save Anyway, Save As, with the differences visible. (https://developer.apple.com/library/archive/documentation/DataManagement/Conceptual/DocumentBasedAppPGiOS/ResolveVersionConflicts/ResolveVersionConflicts.html)
13. **Stale data.** Mark the age ("Updated 4 min ago"), refresh in place without scroll jump, never silently swap content under the cursor.
14. **Zero results.** State it plainly, echo the query, keep the field editable, suggest corrections and broader terms, never a dead end and never a joke at the user. (https://www.nngroup.com/articles/search-no-results-serp/)
15. **Oversized inputs.** Long titles truncate with an ellipsis in the middle for filenames (macOS convention), full text in a tooltip; large pastes and huge files get a progress path, not a hang.
16. **Slow network.** Optimistic UI for the user's own edits, then reconcile; show a quiet syncing indicator; degrade features that require the network without blocking local work. (https://simonhearne.com/2021/optimistic-ui-patterns/)
17. **Resize and small windows.** Toolbar collapses into overflow; sidebars collapse; panels get scroll, not clipping; min window size chosen so the core task is still possible; contents visible during live resize.
18. **Multi-monitor.** New windows open on one display, restored windows check the display still exists, panels do not reopen off-screen.
19. **Keyboard-only.** Every action reachable; Tab order matches visual order; Escape cancels; Space activates; Return commits; shortcuts shown in menus; Full Keyboard Access works.
20. **Screen readers.** Every control has a label; icon-only buttons have accessibility labels; live regions announce progress; custom canvases expose their model.
21. **Dark and light.** Both complete, or one deliberately (this portfolio ships light by default; a darkroom-style app is the named exception). Never a light control on a dark surface because a token was missed.
22. **High contrast and increased contrast.** Honor the system setting; Linear's approach is a contrast input that regenerates the theme.
23. **Localization width.** Expect 20-35 percent growth for German and Finnish, 35-50 percent on short labels; never fixed-width buttons or truncated menu items. (https://localeproof.com/blog/text-expansion-by-language/)
24. **Reduced motion.** Honor the setting by removing or shortening transitions; never carry meaning only in motion.
25. **Text size and zoom.** WCAG 1.4.4: text resizes to 200 percent without clipping or overlap. Dense UIs must still not overlap. (https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-scale.html)
26. **Printing and export (where relevant).** Page setup honored, headers and footers, no on-screen chrome in the output, export progress and a Reveal in Finder at the end.

---

## 3. Micro-interaction and motion timing

**Durations that read as instant vs deliberate.**
- Under 100 ms: reads as instantaneous. No animation needed, and often none wanted. (Nielsen; Buchheit)
- 100 ms: simple state feedback such as a checkbox, toggle, hover fill. (NN/G animation duration: "roughly 100 ms")
- 150-200 ms: tooltips, chip selection, small element appear and disappear. (M3 short3, short4)
- 200-300 ms: modal, sheet, drawer, popover; "substantial screen changes." (NN/G; M3 medium2 = 300 ms is the most common)
- 300 ms: the ceiling for product UI. "UI animations should generally stay under 300ms." (Kowalski)
- 500 ms: "animations start to feel like a real drag." Reserve for full-screen transitions and marketing. (NN/G)
- Exit shorter than enter: "a popup window may take 300ms to appear, but only 200 or 250ms to disappear." (NN/G) (https://www.nngroup.com/articles/animation-duration/)

**Easing.** Enter decelerates (fast start, settles), exit accelerates (leaves quickly). Linear only for loops and progress. Springs are acceptable for direct-manipulation objects (drag release, snap) because they model a physical settle, but they must finish inside the same budgets.

**When NOT to animate.**
- Anything keyboard-initiated or used hundreds of times a day: command palettes, context menus, switching panels, transport controls, scrubbing. (Freiberg; Kowalski)
- Sibling tooltips once one is open.
- Anything under the pointer during a drag; the object must track the pointer with zero lag.
- When Reduce Motion is on.
- When the animation would hide a state change the user needs to see now (error appears, undo applies).

**Hover and press.** Every interactive element needs a hover state, a pressed state, a focused state, a disabled state. The most common unfinished tell in shipped web-tech desktop apps is a hover lift with no `:active` response, so the click feels like it missed. Hover intent: use a short delay (around 100-300 ms) before opening a hover menu so a pass-through does not fire it; once open, adjacent items switch instantly.

**Focus rings.** WCAG 2.4.7 requires a visible focus indicator; 2.4.11/2.4.13 Focus Appearance defines a minimum of a 2 px perimeter equivalent and 3:1 contrast against the adjacent unfocused colors; 1.4.11 requires 3:1 for control boundaries in every state. macOS draws the accent-colored ring on native controls; custom controls must draw their own and must not show it on mouse click (`:focus-visible`). (https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

**Cursor changes.** Resize arrows at every draggable edge and handle, I-beam over editable text, pointing hand over links only (not over buttons; buttons keep the arrow on macOS), grabbing hand during a pan, poof for a drop that deletes, not-allowed for an invalid drop. A cursor that does not change at a resizable edge is a tell that the edge was never meant to be found.

**Drag ghosts and drop targets.** Ghost is translucent, tracks the pointer, is sized like the source (or a stacked badge with a count for multiples). Drop target highlights the moment the pointer enters and unhighlights when it leaves. Insertion indicators for ordered lists and timelines. Copy shows a plus badge. Escape cancels a drag and the ghost animates home.

**Snapping feedback.** Snap must be visible (guide line, edge highlight) and felt (the object jumps to the snap point and holds against small pointer motion). Show the guide only while snapped. Provide a modifier to disable snapping temporarily (Command on macOS by convention in many pro tools).

**Haptics.** Not applicable on Mac except trackpad force click; do not design around it.

---

## 4. Copy tone and microcopy

**Button labels as verbs.** Apple: buttons name the action ("Add to Favorites," "Don't Save"). Microsoft: "Instead of a generic Submit button, use a verb corresponding to the user action" and "every button represents an action." Never OK/Cancel when a verb exists; never Yes/No.

**Capitalization per platform.**
- macOS: title-style for menu titles, menu items, push buttons, and control labels or headings. Sentence-style for checkboxes, radio buttons, and dialog message text. Windows and tabs follow title style. (https://leopard-adc.pepas.com/documentation/UserExperience/Conceptual/AppleHIGuidelines/XHIGText/XHIGText.html; Apple Style Guide: https://help.apple.com/pdf/applestyleguide/en_US/apple-style-guide.pdf)
- Windows and Material: sentence case everywhere. Mixing the two conventions inside one app is a fast tell.

**Ellipsis.** In a menu item or button, the ellipsis means the command needs more input before it acts: a dialog, a sheet, a file picker. Omit it for immediate commands and for commands that open a panel or only sometimes show an alert. Type the real ellipsis character, not three periods, so assistive tech reads it correctly. Apple's own icon inconsistency shows how quickly this convention erodes. (https://tidbits.com/2019/08/30/less-is-more-apples-inconsistent-ellipses-icons-inspire-user-confusion/)

**Error messages.** What happened, why if it helps, what to do, in that order. Plain words, no codes as the primary text, no blame, no humor, near the source, preserve the user's work. Stripe's bar: the error links to the fix. Microsoft's bar: "Be ready to lend a hand." NN/G's bar: "concisely and precisely describe the issue" and "offer constructive advice."

**Confirmation wording.** Title asks the specific question with the object named. Buttons answer the title in the same words ("Delete Clip" / "Keep Clip"). Consequence stated in one line ("This can't be undone" only when true).

**Empty-state copy that teaches.** One line of what belongs here, one line of how to add it, one primary action. Not "No items."

**Tooltips.** Supplement, never the only place an instruction lives. "Users shouldn't need to find a tooltip in order to complete their task." Icon-only buttons still need a text label for screen readers and a tooltip for sighted users. Keyboard-focus must show tooltips too. (https://www.nngroup.com/articles/tooltip-guidelines/)

**Menu item naming.** Verb first, object second ("Export Frame," "Reveal in Finder"). Dynamic items reflect the target ("Undo Move Clip," "Hide Inspector"). One term per concept across menu, toolbar, tooltip, and docs; a "clip" in the menu is never a "segment" in the inspector.

**Jargon.** Apple: "Don't use technical jargon or programming terms in interface elements." Speak in the user's vocabulary (for editors: bin, clip, sequence, in point, scrub, render).

---

## 5. Defaults and sensible-by-default design

- **No setup required.** A pro tool should be productive within the first minute with zero preferences touched. Every preference is a decision the team declined to make. Linear: "good defaults and eliminate the need for excessive customization." Getting Real: make opinionated software.
- **Progressive disclosure.** Nielsen (2006): defer advanced or rarely used features to a secondary surface so the primary is learnable and less error-prone. In inspectors: the common six properties visible, the rest behind a disclosure that remembers its state. (https://www.nngroup.com/videos/progressive-disclosure/)
- **Remember the last choice.** Export format, destination folder, panel sizes, sort order, zoom level, selected tool: every one persists per document or per app as appropriate. A dialog that reopens to factory settings each time is unfinished.
- **Saved workspaces and layouts.** Named layouts, a reset-to-default, and a key to toggle. Panels remember position, size, and collapsed state.
- **Restore state on relaunch.** Windows, open documents, selection, scroll and playhead position, sidebar width. macOS does this by default; a web-tech app has to implement it explicitly, and its absence is felt on the first relaunch.
- **Defaults are a design output.** Default project settings should match what the target user does most, not what the engineer tested with.

---

## 6. Consistency systems

- **Type scale.** One scale, non-linear, 5-7 steps. Two families at most (UI and display). Two weights carry the UI. Tabular figures for any column of numbers and any timecode.
- **Spacing on a grid.** One spacing scale (4 or 8 px base). Every margin and gap is a scale value. Optical spacing beats measured spacing when the two disagree, but only by design.
- **Control heights.** One height per size class (for example 22 px small, 28 px regular on macOS-density UIs). Inputs, buttons, and popups in the same row share height and baseline.
- **One accent color.** Selection, focus ring, primary button, active state all use it. Semantic colors (destructive red, warning amber, success green) are the only other saturated colors.
- **Icon sets.** One family, one stroke weight, one corner radius, one optical size. Raycast's rule: "the same rules for stroke width and corner radii." A single off-family icon reads as a patch.
- **Radii.** One radius per level (control, card, window). Nested radius equals the parent radius minus the padding, so the inner corner stays concentric.
- **Alignment.** Labels align to a common left edge; values align to each other; icon and label share a baseline. Optical adjustment: lower icons a pixel against text, nudge a play triangle right to center its visual mass. (https://marvelapp.com/blog/optical-adjustment-logic-vs-designers/; https://bjango.com/articles/opticaladjustments/)
- **Elevation.** A fixed set of levels (Linear uses five). Shadows change with level, never per component.
- **Why inconsistency reads as unfinished.** Linear's own observation: alignment work "isn't something you'll immediately see but rather something that you'll feel after a few minutes." Inconsistency is legible as "different people, different weeks, nobody did the pass." Jakob's law makes it worse: the user's model of the platform predicts where things should be, and each miss costs trust.

---

## 7. Performance as a feature

- **Perceived latency budgets.** Input acknowledgment under 100 ms (Nielsen, RAIL), Superhuman under 50 ms; keep flow under 1 s; anything over 10 s needs determinate progress and cancel. Doherty: under 400 ms round trips make a tool feel "addicting."
- **Optimistic UI.** Apply the user's edit locally and immediately, reconcile with the server later, roll back visibly if it fails. Big UX gain for small engineering cost. (https://simonhearne.com/2021/optimistic-ui-patterns/)
- **Keep the UI thread free.** Decode, render, export, and index off the main thread. The window must resize, scroll, and accept input during every long operation. A frozen beach ball during export is a finish failure, not a performance nit.
- **Progress vs spinner.** Spinner only for 1-10 s; percent or step count beyond that; always a label naming the work; always cancel.
- **60 fps scrubbing.** 16.7 ms per frame, 10 ms of it available to the app (RAIL). Scrubbing must show a frame per pointer event; if decoding cannot keep up, drop to proxy or nearest keyframe, never to a stale frame. Figma's dragging went from 30 to 60 fps and hitches from 120 ms to 30 ms, and they treat that as a shipped feature.
- **Startup.** Window up in under a second with last state restored; heavy indexing after paint.

---

## 8. How teams decide "done"

- **Scrum's Definition of Done.** "A formal description of the state of the Increment when it meets the quality measures required for the product." If an item does not meet it, it cannot be released. The organization's standards are the minimum. (https://scrumguides.org/scrum-guide.html)
- **Shape Up.** Done means deployed. The team, not QA, owns basic quality; QA finds edge cases which default to nice-to-have. Ship when the work beats the customer's current baseline. (https://basecamp.com/shapeup/3.5-chapter-14)
- **Getting Real.** Make the call; decisions are temporary; it's a problem when it's a problem. Done is a decision, not a discovery.
- **Linear.** Quality is set from the top, the spec is the floor, "polish details before public release, but iterate with beta users afterward." Quality is a continuous standard, not a gate you pass once.
- **Apple.** The chest-of-drawers standard: the back panel is finished too. In practice: consistent conventions, no visible seams, "it just works" as the customer-facing promise.
- **Microsoft's bug bar.** A fixed severity ladder; "any security bug that falls above the Low category must be fixed before release, and this standard is never relaxed, no matter how close the product is to release." The pattern generalizes: define the ladder before the crunch, then do not renegotiate it during the crunch. (https://www.microsoft.com/en-us/msrc/sdlbugbar)
- **Stripe.** Automated acceptance criteria roll back 1,100 of 5,978 deploys in a year without human judgment; readiness is encoded, not felt.
- **Dogfooding.** Windows NT was built on NT daily builds from 1991 on Cutler's insistence; Microsoft coined the term in 1988. If the team does not run its own product for its own real work, it has not seen the states in section 2. (https://en.wikipedia.org/wiki/Eating_your_own_dog_food)
- **Zhuo.** Decide the polish bar for launch as a separate, intentional decision, then critique on first use and again after weeks of use.

Synthesis: teams that ship finished software (a) write the bar down before building, (b) make the builders own basic quality rather than QA, (c) use their own product daily, (d) treat the invisible side as in scope, and (e) declare done as a decision compared against the customer's baseline, not against perfection.

---

## 9. The tells of "almost there" work

What expert reviewers spot in the first five minutes. Grouped; the ordered-by-cost version is in section 12.

**Layout and alignment**
1. Baselines that do not align between an icon and its label, or between a label and its value.
2. Two different corner radii on sibling controls, or a nested radius that is not concentric.
3. Off-grid spacing: one margin 14 px where every other is 16.
4. Mixed control heights in one row.
5. Text clipped by its container, with no ellipsis and no tooltip.
6. Panels that overlap or clip at the minimum window size.
7. A window that opens off-screen or straddles two displays after relaunch.
8. Centered text in a column that should be left-aligned; numbers that are not right-aligned or tabular.

**States**
9. No empty state (a blank list, a blank canvas, no instruction).
10. Spinner with no text, or a spinner that runs past 10 s with no progress.
11. Skeleton that does not match the layout it precedes.
12. Generic error text ("Something went wrong," "Error 500").
13. Error placed far from its source, or shown in a toast that vanishes before it is read.
14. No visible disabled state, or a disabled control that still looks clickable.
15. Zero-results view that is just empty space.
16. Missing media shown as a broken image with no name and no Relink.
17. No unsaved-changes handling on close; or a Save dialog that lacks Cancel or Escape.

**Interaction**
18. Missing hover state on a clickable element.
19. Hover state with no pressed state.
20. No focus ring on custom controls, or a ring that appears on mouse click.
21. Tab order that jumps around the screen.
22. A control unreachable by keyboard; a dialog Escape does not close.
23. Modal on modal.
24. Confirmation dialog on a reversible action, or none on an irreversible one.
25. Undo that skips whole categories of edits (drags, property changes, reorders).
26. Undo menu item that reads "Undo" rather than "Undo Move Clip."
27. A drag with no ghost, a drop target that does not highlight, or a drop that lands with no insertion indicator.
28. Cursor that does not change at a resize edge or over draggable content.
29. Animation on a keyboard-triggered action; command palette that fades in.
30. Motion longer than 300 ms on a routine transition; enter and exit with the same duration.
31. Ignores Reduce Motion.
32. Scrubbing that lags or shows stale frames.
33. UI that freezes during export or import.

**Copy**
34. Placeholder copy or lorem ipsum anywhere; stray TODO strings.
35. Title case and sentence case mixed within one dialog.
36. Buttons labeled OK / Yes / No where a verb exists.
37. Ellipsis on a command that acts immediately, or missing on one that opens a dialog.
38. Three periods instead of the ellipsis character.
39. Two words for one concept across menu, toolbar, and inspector.
40. Unlabeled icons with no tooltip and no accessibility label.
41. Instructions that exist only inside a tooltip.
42. Trailing periods on button labels; missing periods on full-sentence error text.

**Consistency and system**
43. One icon from a different family or stroke weight.
44. Two accent colors; a hard-coded blue next to the token blue.
45. Shadows that differ per component instead of per elevation level.
46. Light control on dark surface (or the reverse) because a token was missed.
47. Contrast under 4.5:1 on body text or under 3:1 on control boundaries.
48. Preferences and export dialogs that forget the last choice.
49. Panels and window size not restored on relaunch.
50. No menu bar item for a feature that exists only in a toolbar or context menu; or a context menu that shows shortcuts.
51. German or French strings that truncate a button.
52. Text that overlaps at 200 percent zoom or larger system text.

---

## 10. Finish Rubric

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

## 11. State Coverage Checklist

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

## 12. Tells, ordered by how cheaply each is fixed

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

## Appendix: key sources by section

- Apple HIG (current): https://developer.apple.com/design/human-interface-guidelines/ (menus, toolbars, windows, undo-and-redo, drag-and-drop, alerts, writing, loading, motion, pointing-devices)
- Apple HIG (archived, quotable): https://leopard-adc.pepas.com/documentation/UserExperience/Conceptual/AppleHIGuidelines/
- Apple Style Guide: https://help.apple.com/pdf/applestyleguide/en_US/apple-style-guide.pdf
- Microsoft writing style: https://learn.microsoft.com/en-us/windows/apps/design/style/writing-style
- Material 3 motion tokens: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs
- NN/G: heuristics, response times, animation duration, progress indicators, error messages, confirmation dialogs, tooltips, empty states, no-results, progressive disclosure (URLs inline above)
- WCAG 2.2 Understanding: contrast minimum, non-text contrast, focus appearance, reflow, resize text (URLs inline above)
- RAIL: https://web.dev/articles/rail
- Doherty threshold: https://lawsofux.com/doherty-threshold/
- Superhuman speed: https://blog.superhuman.com/superhuman-is-built-for-speed/
- Linear redesign and method: https://linear.app/now/how-we-redesigned-the-linear-ui; https://linear.app/method; https://www.figma.com/blog/karri-saarinens-10-rules-for-crafting-products-that-stand-out/
- Raycast: https://www.raycast.com/blog/a-fresh-look-and-feel; https://www.raycast.com/blog/a-technical-deep-dive-into-the-new-raycast
- Refactoring UI notes: https://maibuith.com/notes/refactoring-ui
- Rauno Freiberg: https://rauno.me/craft/interaction-design
- Emil Kowalski: https://emilkowal.ski/ui/you-dont-need-animations
- Viget skeleton study: https://www.viget.com/articles/a-bone-to-pick-with-skeleton-screens
- Optimistic UI: https://simonhearne.com/2021/optimistic-ui-patterns/
- Basecamp: https://basecamp.com/gettingreal; https://basecamp.com/shapeup/3.5-chapter-14
- Stripe culture: https://newsletter.pragmaticengineer.com/p/stripe; https://newsletter.pragmaticengineer.com/p/stripe-part-2
- Figma performance: https://www.figma.com/blog/improving-scrolling-comments-in-figma/; https://www.figma.com/blog/keeping-figma-fast/
- Scrum Definition of Done: https://scrumguides.org/scrum-guide.html
- Microsoft bug bar: https://www.microsoft.com/en-us/msrc/sdlbugbar
- Dogfooding history: https://en.wikipedia.org/wiki/Eating_your_own_dog_food
- Optical alignment: https://bjango.com/articles/opticaladjustments/; https://marvelapp.com/blog/optical-adjustment-logic-vs-designers/
- Text expansion: https://localeproof.com/blog/text-expansion-by-language/
- Nested modals: https://smart-interface-design-patterns.com/articles/the-case-against-nested-modals/
- Bret Victor: https://jamesclear.com/great-speeches/inventing-on-principle-by-bret-victor
- Jobs, chest of drawers: https://mickmel.substack.com/p/whats-on-the-back-of-your-cabinet
