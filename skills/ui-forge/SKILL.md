---
name: UI Forge
slug: ui-forge
description: End-to-end UI, page, and screen pipeline. Brief intake, DIVERGE via the frontend-design plugin plus design-shotgun variants, render and SCREENSHOT-VERIFY on a real viewport (never trust HTTP 200 or "file exists"), review with iris, converge, then build production. LIGHT-mode by default, responsive with no horizontal body scroll, verify-by-looking. Use for "design a screen", "build a UI", "design this page", "lay out this view", "make this screen".
category: design
complexity: advanced
version: "1.0.0"
author: "ID8Labs"
triggers:
  - "ui-forge"
  - "/ui-forge"
  - "design a screen"
  - "design this page"
  - "build a UI"
  - "build the UI"
  - "lay out this view"
  - "make this screen"
  - "design the page"
  - "screen design"
  - "page layout"
tags:
  - design
  - ui
  - ux
  - frontend
  - page
  - screen
  - pipeline
  - id8labs
---

# UI Forge

The codified end-to-end pipeline for a UI, page, or screen. It exists so we stop
re-deriving the process every time. Sibling to **logo-forge** (marks/identity); UI Forge
owns screens and pages.

**UI Forge orchestrates the existing `frontend-design` plugin and `design-shotgun` — it
does not replace them.** It is the wrapper that sequences intake -> divergence ->
screenshot-verification -> taste review -> convergence -> production, and enforces the
house rules at each gate.

---

## When To Use

- A new page, screen, view, dashboard, or flow.
- A redesign or restyle of an existing surface.
- "Show me options" for a layout, or "make this screen not look templated."

## When NOT To Use

- A logo, app icon, brand mark, or wordmark -> that is **logo-forge**.
- Pure copy/voice with no layout -> that is **voz**.
- A quick lint/spec-check of existing UI with no build -> just call **`iris`** directly.

---

## Hard Gates (house rules — non-negotiable)

1. **Verify by screenshot, never by status.** A running server, an HTTP 200, or a present
   file is NOT proof the screen works. Render it on a real viewport and LOOK before you
   claim it's done.
2. **LIGHT-mode by default.** There is a portfolio-wide dark-mode moratorium — every
   surface ships light. The only sanctioned dark exceptions are **/login** and the
   **darkroom** (timelapse) surface. Do not invent others; do not "helpfully" add a dark
   theme.
3. **No horizontal body scroll, ever.** Responsive by construction: relative units,
   flex/grid, wide content (tables, code, diagrams) scrolls inside its own container. Fix
   overflow at the shared choke point, not per-page.
4. **HTML is the working/iteration surface.** Anything handed to a third party or meant
   for a glance goes out as **PNG/PDF**, never raw HTML. Deliver raw files, not Claude
   Artifacts.
5. **Brand marks come from logo-forge.** If the screen needs a logo/app-icon, cross over
   to **logo-forge**; don't hand-draw a stiff mark inline.

---

## The Pipeline

### 1. Brief intake
In a few lines (bring the read, don't menu the user):
- **What screen, for whom,** and where it lives (project + route). Detect the project so
  the right `DESIGN.md` governs.
- **The job of the page:** the one thing a user must do or feel.
- **Content inventory:** the real elements (nav, hero, table, form, empty state...).
- **Register + constraints:** density, tone, existing system tokens, breakpoints.

Write `BRIEF.md` to the working dir as the single source.

### 2. DIVERGE — frontend-design plugin + design-shotgun
Generate several real directions before committing.

- **Tool:** the **`frontend-design`** plugin (`frontend-design:frontend-design`) for
  distinctive, non-templated direction; and **`design-shotgun`** to spin up multiple
  variants and a comparison board.
- Keep variants LIGHT-mode and responsive from the first pixel.
- Save variants so they can be viewed side by side.

### 3. RENDER + SCREENSHOT-VERIFY on a real viewport
This is the gate that catches the lie.

- Serve/open each variant and **screenshot it at real widths** (mobile ~390px, desktop
  ~1440px). Tools: the **`browse`** skill, playwright, or headless Chrome; the
  claude-in-chrome MCP for a live browser.
- **Look at every screenshot.** Confirm it rendered, confirm no horizontal body scroll,
  confirm light-mode. A green build is not a verified screen.
- Kill anything broken here before taste review — don't waste iris on a variant that
  doesn't render.

### 4. REVIEW — iris
- **Tool:** the **`iris`** design agent (`iris-design-guardian`, `/iris`). Grade against
  her rubric and the project `DESIGN.md`; lead with what works; name the two weakest axes
  and the one-line fix each.
- Confirm the house gates hold (light, no side-scroll, tokens on-system).

### 5. CONVERGE
Pick the direction. State why in one line, name one alternative for perspective, proceed
unless the user notes. Fold iris's fixes into the chosen variant.

### 6. BUILD production
- Implement the converged screen in the project's real stack (TypeScript/Next.js default;
  match the codebase — reuse the established pattern, never reinvent a solved one).
- Pull brand marks from **logo-forge** output if needed.
- **Re-run step 3's screenshot-verify on the production build** across viewports. Looking
  is the close-out, not the start.
- If it's a deliverable for a third party or a glance, export **PNG/PDF**; the live
  URL/HTML is the working surface.

---

## Output

- `BRIEF.md`, the variants, the verification screenshots (mobile + desktop), iris's read,
  the built production screen, and any PNG/PDF deliverable.
- A 5-bullet summary: the chosen direction, why, what iris flagged, the screenshot-verify
  result (with viewports), and where it's deployed/lives.

## Toolbelt (who does what)

| Step | Tool / Agent |
|------|--------------|
| Diverge | `frontend-design` plugin + `design-shotgun` |
| Render + verify | `browse` / playwright / headless Chrome / claude-in-chrome MCP -> screenshots you LOOK at |
| Taste review | `iris` (`iris-design-guardian`, `/iris`) |
| Copy/voice | `voz` |
| Brand marks | **logo-forge** (cross-reference) |
| Build | project stack (TS/Next default), reuse established patterns |
