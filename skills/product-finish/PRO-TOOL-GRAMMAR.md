# Pro-Tool Grammar (the conventions a pro user's hands already know)

Distilled from research/01-pro-tool-grammar.md, which documents Premiere Pro, Avid Media Composer, Final Cut Pro, DaVinci Resolve, CapCut, Lightroom Classic, Capture One, Logic Pro and Ableton Live app by app with sources. This file carries the cross-cutting facts, the shared-grammar table (break one and the tool feels wrong before the user can say why), the house dialects (legitimate divergences; pick one and stay consistent, never blend), and the must-honor checklist. Go to the research file for the per-app detail and citations.

How to use in CONVENTION mode: find the row, compare the build, then decide dialect or break. A break in the shared table is a finish note. A divergence inside the dialects table is legitimate if the product states its reason and applies it everywhere.

---

## Part 2. Cross-cutting facts

### 2.1 Why video and photo tools are dark

The reason is not fashion. The human visual system judges color relative to its surround; a colored or very bright surround shifts perceived hue and tone inside the image (simultaneous contrast), so color-critical software keeps the surround neutral and close in lightness to the content (https://www.johnpaulcaponigro.com/blog/5810/simultaneous-contrast/, https://photography.tutsplus.com/tutorials/want-better-color-use-neutral-gray-themes-in-adobe-photoshop-and-lightroom--cms-23342). A very light surround makes shadows look deeper than they are and a very dark surround makes highlights look brighter, which is why the recommendation is a neutral gray near the image's own value rather than pure black (https://kdvlabel.com/neutral-gray/). Adobe exposes this as a brightness slider (Premiere) and a backdrop color choice (Lightroom); Resolve just ships near-black because grading suites are dim rooms. Secondary reasons cited by practitioners are eye fatigue over long sessions and letting the footage carry all the color (https://www.quora.com/Why-are-most-video-editing-programs-in-a-dark-user-interface-with-no-option-to-change-to-a-lighter-more-visible-one). The consequence for a new tool: chrome must be low chroma; every saturated pixel in the UI competes with the image.

### 2.2 Timecode display

Every NLE shows HH:MM:SS:FF. Semicolons between seconds and frames (01:00:00;00) mean drop-frame; colons mean non-drop; this is how editors confirm a format at a glance without opening settings (https://sonix.ai/resources/what-is-drop-frame-vs-non-drop-frame-timecode/, https://support.3playmedia.com/hc/en-us/articles/227730848-Understanding-SMPTE-Timecode-and-Drop-Frame-vs-Non-Drop-Frame). Timecode fields are editable in every pro NLE and accept shorthand (type 100 to mean one second, +100 to move forward one second). Premiere shows current time at the bottom left of monitors in blue; Final Cut puts it in the toolbar dashboard; Resolve puts it above each viewer with a source/record toggle; Avid shows it in the tracking information line of the Composer window.

### 2.3 Undo depth, by app

| App | Default depth | Ceiling | History UI |
|---|---|---|---|
| Premiere Pro | 32 | 100 (Preferences > General) | History panel |
| Avid Media Composer | 32 per legacy docs | Unverified for current builds | Edit > Undo/Redo list |
| Final Cut Pro | Session | No preference, no numeric cap | None |
| DaVinci Resolve | Unlimited in practice | None documented | Edit > History (last 20), per page |
| Lightroom Classic | Unlimited in session | None | History panel, persists in catalog |
| Logic Pro | Preference | High | Edit > Undo History |

Sources: https://community.adobe.com/t5/premiere-pro-discussions/increase-the-number-of-undos/td-p/3323168, https://community.avid.com/cfs-filesystemfile.ashx/__key/CommunityServer.Components.PostAttachments/00.00.35.64.80/CheatSheetv1.pdf, https://creativecow.net/forums/thread/undo-in-fcpx/, https://motionarray.com/learn/davinci-resolve/how-to-undo-in-davinci-resolve/. The pattern: a pro tool never surprises the user by running out of undo mid-task, and the good ones show the stack.

### 2.4 What a right-click on a clip offers, by app

The context menu is where a tool shows whether it understands its own object model. Length is not the goal; the pattern is that the menu is specific to the thing clicked, groups related verbs with separators, and repeats the shortcut beside each verb.

| App | Clip context menu, representative entries (top to bottom) | What it reveals |
|---|---|---|
| Premiere Pro (timeline) | Cut, Copy, Paste Attributes, Clear, Ripple Delete, Unlink, Group, Nest, Make Subsequence, Multi-Camera, Label, Speed/Duration, Audio Gain, Frame Hold Options, Field Options, Scale to Frame Size, Set to Frame Size, Enable, Rename, Reveal in Project, Reveal in Finder, Properties | Editing verbs first, media utilities last; Enable is a checkbox that disables the clip in place |
| Avid (timeline segment) | Add Edit, Match Frame, Reverse Match Frame, Find Bin, Clip Color, Render, Lock Tracks, Sync Point Editing | Short; Avid expects the keyboard and toolbars to carry the verbs |
| Final Cut Pro (timeline) | Open Clip, New Compound Clip, Create Storyline, Lift from Storyline, Overwrite to Primary Storyline, Change Duration, Detach Audio, Expand Audio, Break Apart Clip Items, Disable, Solo, Reveal in Browser, Assign Audio Roles, Assign Video Roles | Storyline verbs dominate because the object model is storyline-first |
| DaVinci Resolve (Edit page) | Clip Attributes, Clip Color, Flags, Markers, Change Clip Speed, Retime Controls, Take Selector, Multicam, Render in Place, Create Fusion Clip, New Compound Clip, Open in Timeline, Find in Media Pool, Reveal in Finder, Enable Clip, Remove Attributes | Attributes and speed near the top; page-crossing verbs (Fusion, render) are here because pages are rooms |
| CapCut (timeline) | Copy, Cut, Delete, Split, Freeze, Detach Audio, Replace Segment, Create Compound Clip, Mirror, Rotate | Short and verb-only; no metadata verbs because there is no metadata layer |
| Lightroom Classic (grid) | Open in Loupe, Lock to Second Window, Set Flag, Set Rating, Set Color Label, Add to Quick Collection, Stacking, Create Virtual Copy, Develop Settings, Metadata Presets, Rotate, Metadata, Export, Email Photo, Show in Finder, Go to Folder in Library, Remove Photo | Rating and organization verbs first; Develop is a submenu, not the headline |
| Capture One (browser) | Rating, Color Tag, New Variant, Clone Variant, Adjustments (Copy, Apply, Reset), Move To, Show in Finder, Process, Delete | Variant creation is a first-class verb; process (export) is one click away |

### 2.5 The first screen, by app

What a user sees after launch and before any media exists. Each is a decision the tool has made on the user's behalf.

| App | First screen | What it commits the user to | Empty-state copy or affordance |
|---|---|---|---|
| Premiere Pro | Home: recent projects, New Project, Open Project, tutorials | Then Import mode: file browser with scrubbable thumbnails and a tray | "Select media to import" style tray plus a Create button; the empty sequence is never the first view |
| Avid | Select Project dialog: Private, Shared, External; New Project asks raster, frame rate, color space | Format decided before the editor opens | None inside the editor; the bins are simply empty |
| Final Cut Pro | Untitled library with one event, empty browser | Library > Event model | Import Media button centered in the browser; New Project affordance in the empty timeline |
| DaVinci Resolve | Project Manager: grid of project thumbnails with one Untitled Project | Database-backed projects | Double-click Untitled or click New Project; then the Media or Cut page |
| CapCut | Home: large Create Project, templates, AI tools, cloud, recent projects | Consumer template funnel | Empty timeline reads as a drop target; Import button in the Media tab |
| Lightroom Classic | Library grid, empty, Import button bottom left | Catalog model | Folders panel empty, All Photographs (0) |
| Capture One | Catalog or Session choice, then empty Browser on the Library tab | Container model up front | Import Images button; tethered Capture tool waiting for a camera |
| Logic Pro | Project chooser with templates (Empty Project, templates by genre), then a New Tracks sheet | Track type before anything else | The New Tracks sheet asks Audio, Software Instrument, Drummer, External MIDI |
| Ableton Live | Opens straight into a default Set with two MIDI and two audio tracks | Nothing; you are in the instrument | Info View explains whatever the pointer touches |

The pattern worth copying: the two most respected pro tools for new users (Final Cut, Ableton) drop the user into a usable surface with one obvious affordance; the two most demanding (Avid, Resolve) front-load a project decision. Neither shows a blank timeline with no hint.

### 2.6 How they present shortcuts to the user

| App | Shortcut editor | Discovery aids |
|---|---|---|
| Premiere Pro | Visual keyboard, purple = application, green = panel, hover shows command name, presets for Avid and FCP 7 | Menus show shortcuts; tooltips on tool buttons show the letter |
| Avid | Command Palette with drag-to-key mapping and Menu to Button reassignment; the keyboard is a user-owned setting saved with the profile | Tooltips on every button; printed default keyboard PDF |
| Final Cut Pro | Command Editor with virtual keyboard, modifier tabs, searchable command list, saveable command sets | Menus show shortcuts; the Command Editor highlights keys by command group color |
| DaVinci Resolve | Keyboard Customization with list plus visual keyboard, presets for Premiere, FCP 7, Avid | Menus show shortcuts; the Cut page shows edit verbs as large labeled buttons |
| CapCut | Shortcut editor from a keyboard icon in the top bar, presets and reset | A shortcut list in the top ribbon |
| Lightroom Classic | No editor; fixed | Menus show shortcuts; Cmd+/ shows the current module's shortcut sheet |
| Capture One | Edit Keyboard Shortcuts dialog, list-based, with saveable sets | Menus show shortcuts |
| Logic Pro | Key Commands window (Option+K), searchable, presets, many commands with no menu item | Menus show shortcuts; a dot marks commands that have keys |
| Ableton Live | Fixed | Info View shows the shortcut in context for the element under the pointer |

Sources: https://www.studiobinder.com/blog/adobe-premiere-pro-keyboard-shortcuts/, https://blog.frame.io/2024/06/17/the-avid-keyboard-shortcuts-you-should-be-using/, https://support.apple.com/guide/final-cut-pro/keyboard-shortcuts-ver90ba5929/mac, https://pixflow.net/blog/davinci-resolve-keyboard-shortcuts/, https://droidcrunch.com/keyboard-shortcuts-for-capcut/, https://support.apple.com/guide/logicpro/key-commands-overview-lgcp32e85cd9/10.7/mac/11.0.

### 2.7 How they signal missing media

All five NLEs converge on one signal: a red frame with white or yellow text where the picture should be, plus an icon on the clip in the browser, plus a relink dialog on open that lists every missing item and offers Locate. Final Cut adds a yellow triangle and differentiates eleven missing-thing types with the same red frame (https://support.apple.com/guide/final-cut-pro/alert-icons-verd1f977a7/mac). Premiere adds a question-mark icon in the Project panel (https://www.premiumbeat.com/blog/how-to-fix-the-media-offline-error-in-premiere-pro/). Lightroom uses an exclamation badge on the thumbnail. Nothing silently substitutes black or a blank; the red frame is loud on purpose so it cannot ship in a render unnoticed.

---

## Part 3. Shared grammar versus house dialects

### 3.1 The grammar every pro tool shares

These are the conventions a user's hands already know. Break one and the tool feels wrong before the user can say why.

| Convention | Premiere | Avid | FCP | Resolve | CapCut | LrC | C1 |
|---|---|---|---|---|---|---|---|
| Space toggles play | yes | yes | yes | yes | yes | n/a | n/a |
| JKL shuttle, L presses accelerate | yes | yes | yes | yes | yes | n/a | n/a |
| I and O mark in/out | yes | yes | yes | yes | no | n/a | n/a |
| Left/Right arrow = 1 frame step | yes | yes | yes (, and .) | yes (, and .) | yes | n/a | n/a |
| Shift + step = larger step | 5 frames | 10 frames | 10 frames | 5 frames | varies | n/a | n/a |
| Cmd+Z / Shift+Cmd+Z undo, redo | yes | yes | yes | yes | yes | yes | yes |
| M drops a marker at playhead | yes | mapped | yes | yes | yes | n/a | n/a |
| N or S toggles snapping | S | n/a | N | N | magnet button | n/a | n/a |
| Cmd + / Cmd - zoom, Shift+Z or \ fit | = and -, \ | mapped | Cmd+/-, Shift+Z | Cmd+/-, Shift+Z | Ctrl+/-, Shift+Z | n/a | Cmd+/- |
| Single-letter tool keys (A/V select, B blade, T trim) | V, C, B, N | Smart Tool | A, T, P, B, R | A, T, B | none | R, Q, W tools | cursor tools |
| Double-click a browser clip opens it in a source view | yes | yes | yes | yes | yes | Loupe | Viewer |
| Right-click gives a long clip-specific menu | yes | yes | yes | yes | yes | yes | yes |
| Per-parameter reset affordance in the inspector | reset icon | Effect Editor | hooked arrow | arrow | icon | double-click label | arrow |
| Keyframe diamond beside animatable values | stopwatch + diamond | keyframe track | diamond | diamond | diamond | n/a | n/a |
| Red frame for offline media | yes | yes | yes + triangle | yes | placeholder | ! badge | offline badge |
| Relink dialog on open listing missing items | yes | yes | yes | yes | yes | Locate | Locate |
| Background render/export with visible progress and cancel | AME queue | Background Queue | Background Tasks | Render Queue | modal | top-left bar | Batch queue |
| Export presets, with platform-named presets | yes | templates | destinations | yes | share targets | presets | recipes |
| Estimated output size shown before export | yes | no | yes | yes | yes | yes | no |
| Saved, named layouts | workspaces | workspaces/toolsets | workspaces | layout presets | layouts | fixed | workspaces |
| Semicolon vs colon timecode | yes | yes | yes | yes | n/a | n/a | n/a |
| Dark, low-chroma chrome; content is the only color | yes | yes | yes | yes | yes | yes, configurable | yes |
| Shortcuts shown in menus | yes | yes | yes | yes | yes | yes | yes |
| A keyboard editor with a visual keyboard or search | visual | drag-map | visual + search | list + presets | list + presets | none | list |

### 3.2 House dialects

These are places where the apps diverge and each is legitimate. A new tool must pick one dialect and be consistent; it should not blend them.

| Question | Dialect A | Dialect B | Dialect C |
|---|---|---|---|
| Timeline model | Tracks with free placement (Premiere, Avid, Resolve, CapCut) | Magnetic primary storyline with connected clips (FCP) | Two views of the same material, grid and timeline (Ableton) |
| How trim type is chosen | Separate tools with letters (Premiere B/N/Y/U) | One context-sensitive tool that changes by pointer position (FCP Trim, Resolve smart trim, Avid Smart Tool) | Edge-drag only, no ripple (CapCut) |
| Where the inspector lives | A dockable panel that can be anywhere (Premiere Effect Controls) | A fixed right column with tabs (FCP, Resolve, CapCut, Lightroom) | Tool stacks under tabs on the left (Capture One) |
| Room switching | Header mode tabs plus a workspace dropdown (Premiere) | Bottom page tabs, each a fixed room (Resolve) | Module picker top right (Lightroom) | 
| Saved layouts | Named workspaces in a menu (Premiere, FCP, Capture One) | Numbered, keyed screensets (Logic) | Buttons on an edge toolbar (Avid) |
| Marking clips as good or bad | Flags P/X/U plus stars and color labels (Lightroom) | Favorite F (green bar) and Reject Delete (red bar) plus keywords (FCP) | Clip colors and flags (Resolve) |
| Empty project first screen | Import mode (Premiere) | Project Manager grid (Resolve) | Create Project plus templates (CapCut) | Untitled library with Import Media (FCP) | Project dialog with format questions first (Avid) |
| Export entry point | Full-screen mode with destinations column (Premiere) | Share button and destinations list (FCP) | A whole Deliver page with a render queue (Resolve) | One dialog (CapCut) | Recipes plus batch queue (Capture One) |
| Before/after for color | Y views and backslash (Lightroom) | Wipe against a still (Resolve) | Bypass checkbox or fx toggle (Premiere, FCP) | Press-and-hold compare (CapCut) |
| Media container | Project with bins as folders (Premiere, Resolve) | Bins as files in a project (Avid) | Library > Event > Project (FCP) | Catalog vs Session (Capture One) |
| Undo scope | One global stack (Premiere, FCP) | One stack per page (Resolve) | | 
| Panel configurability | Anything docks anywhere (Premiere) | Fixed regions with show/hide toggles (Resolve, FCP, Ableton) | Tool tabs with floating magnetic tools (Capture One) |
| UI density knob | Brightness slider (Premiere) | UI scale 100/150/200 (Resolve) | Font size Small/Large and panel end marks (Lightroom) | Zoom Display percent (Ableton) |

Note the special case of I and O. CapCut does not honor them because its grammar is split-and-delete rather than mark-and-edit; that is a coherent consumer dialect, but a tool that presents itself as professional and skips I/O will be judged as not knowing the language.

---

## Part 4. What a new tool must honor to feel professional

A checklist. Each item is phrased so it can be tested by a person sitting at the tool for five minutes. Items 1 to 12 are the ones whose absence is felt in the first minute.

**Transport and marking**
1. Space toggles play/pause from anywhere in the timeline or viewer, and the key does nothing else.
2. J, K, L shuttle; repeated L or J steps speed up; K stops. Holding K while tapping J or L steps one frame.
3. I and O set in and out points; Shift+I and Shift+O (or equivalent) jump to them; a visible in/out range appears on the ruler.
4. Left and Right arrows (or comma and period) step exactly one frame; the Shift variant steps a larger fixed count that is documented.
5. The playhead can be dragged on the ruler and the viewer updates on every frame during the drag, not only on release.
6. Timecode displays as HH:MM:SS:FF, uses a semicolon for drop-frame, and can be clicked and typed into.

**Timeline**
7. Clips snap to edit points, markers, and the playhead, with a visible snap line, and one key (N or S) toggles snapping.
8. Zoom is on Cmd+plus and Cmd+minus (or = and -), a fit-to-window key exists (Shift+Z or backslash), and zoom centers on the playhead or the pointer, never on the timeline origin.
9. At least ripple and roll trims exist and are distinguishable by cursor or color before the drag begins; slip and slide exist or are documented as absent.
10. Trimming shows the frames on both sides of the edit while trimming, or at minimum a numeric delta in frames.
11. Markers drop with M, appear on the ruler, accept a name and color, and are listed somewhere navigable.
12. Cmd+Z undoes at least 32 steps, redo is Shift+Cmd+Z, and a visible history exists or undo is documented as unlimited.

**Selection and inspection**
13. Single click selects, Shift-click extends, Cmd-click toggles, drag on empty space marquee-selects. Nothing else is bound to a plain click on a clip.
14. Double-click on a browser item opens it in a source or loupe view; double-click on a timeline clip does something documented (opens the inspector, expands audio, or loads it in the source view).
15. Right-click on a clip yields a context menu of at least a dozen relevant actions; right-click on empty timeline space yields a different, shorter menu.
16. An inspector shows the selected item's parameters grouped under labeled, collapsible sections in a stable order.
17. Every inspector section has a reset control and every numeric value can be scrubbed by drag, typed, and reset by double-click or Option-click.
18. Animatable parameters have a keyframe control beside the value, and a set keyframe is visibly different from an unset one.
19. Selecting nothing empties the inspector with a one-line message, not a stale set of controls.

**Keyboard**
20. Every menu item that has a shortcut shows it in the menu, using platform glyphs.
21. A keyboard shortcut editor exists with a search field; a visual keyboard is a strong plus. Presets for at least one competitor's layout is a pro signal.
22. Panel-scoped shortcuts are indicated (color or label) so users understand why a key did nothing.
23. Tools map to single unmodified letters; modifiers change behavior, never the tool.

**State and feedback**
24. Long operations (render, export, transcode, analysis) run in a queue with per-job progress, estimated time, cancel, and a persistent small indicator while the user keeps working.
25. Missing media renders as a loud red placeholder in every view and as a badge in the browser; it never renders as black or blank.
26. On project open, a relink dialog lists every missing item with a Locate action and reports how many were found automatically.
27. The document's dirty state is visible (title bar dot or explicit unsaved indicator) or autosave is stated in the UI.
28. Render or cache status is shown in the timeline (a colored bar above clips) so the user knows what will play in real time.
29. Warnings are inline badges with a hover explanation and a click-through, not modal alerts, unless the operation cannot proceed.

**Media and export**
30. Import shows media as scrubbable thumbnails with duration and a way to mark selects before anything lands in the timeline.
31. Browsers offer at least list and thumbnail views, a text filter, and a filter on some rating or flag state.
32. The export dialog leads with destination or preset, shows resolution, frame rate, duration, and estimated file size before commit, and offers a Send to Queue path alongside Export Now.
33. Custom export presets can be named, saved, and appear in the same list as the built-ins.
34. Output naming supports tokens or at least the project name and a counter.

**Layout and visual language**
35. Layouts can be saved and named; there is a one-step Reset to default layout.
36. Chrome is dark and low chroma; a single accent color marks focus, selection, and the playhead, and nothing else is saturated.
37. Type is small and consistent (one body size, one label size), controls are one height, and the densest panel reads as an instrument, not a form.
38. Hierarchy comes from section headers and spacing, not from color or from icons alone; icons are monoline and one weight.
39. Hover reveals secondary controls (reset, keyframe, hide/show) rather than showing them at all times.
40. A fresh project's first screen is a decision the tool has made for the user: an import surface, a project grid, or an empty browser with one big Import affordance. It is never a blank timeline with no hint.

---

