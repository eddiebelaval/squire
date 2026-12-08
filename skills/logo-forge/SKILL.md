---
name: Logo Forge
slug: logo-forge
description: End-to-end logo, brand-mark, and app-icon pipeline. DIVERGE with image-generation models (not stiff hand-drawn SVG), build a comparison board, CULL with iris and the 16px/mono/knockout tests, CONVERGE to a small role-based system, VECTORIZE the winner to clean SVG, then cut the full icon set with icon-designer and the wordmark with voz. Use for "make a logo", "design an app icon", "brand mark", "logo options", "new identity".
category: design
complexity: advanced
version: "1.0.0"
author: "ID8Labs"
triggers:
  - "logo-forge"
  - "/logo-forge"
  - "make a logo"
  - "design a logo"
  - "design an app icon"
  - "app icon"
  - "brand mark"
  - "logo options"
  - "new identity"
  - "logomark"
  - "icon set for the brand"
tags:
  - design
  - branding
  - logo
  - icon
  - identity
  - pipeline
  - id8labs
---

# Logo Forge

The codified end-to-end pipeline for a logo, brand-mark, or app-icon. It exists so we
stop re-deriving the process every time. Learned the hard way in the Resonance logo
sprint (2026-09-02): **hand-drawn SVG marks read stiff and "engineered." Real craft and
variety come from image-generation models used for DIVERGENCE, then you vectorize the
winner.** This skill bakes that in.

Logo Forge is the mark pipeline. Its sibling is **ui-forge** (screens/pages). If a page
build needs a brand mark, ui-forge calls here.

---

## When To Use

- New logo, wordmark, brand-mark, monogram, or app icon.
- A refresh or variant system for an existing mark.
- "Give me options" for an identity, or "does this icon hold up small."

## When NOT To Use

- A full page/screen/UI -> that is **ui-forge**.
- A one-off illustration or hero image with no identity role -> use the
  higgsfield MCP directly (`higgsfield-operator` skill).
- Picking an off-the-shelf icon library for UI glyphs -> that is **icon-designer** on its own.

---

## Hard Gates (house rules — non-negotiable)

1. **DIVERGE with image-gen, not hand-drawn SVG.** Hand-drawn vector marks read stiff.
   Use image-generation models for variety and craft, THEN vectorize the winner.
2. **A mark that only works on a gradient chip isn't a mark yet — it's a screenshot.**
   Every candidate must survive flat-color, mono (single ink), and knockout (reversed).
3. **The 16px test is a gate, not a nicety.** Every mark is proofed at 16px on BOTH light
   and dark before it can advance.
4. **HTML is the working surface, never the deliverable.** Anything that goes to a third
   party or is meant for a glance goes out as **PNG or PDF**. Never hand over raw HTML.
   (Standing house rule; also see the no-Claude-Artifacts rule — deliver raw files.)
5. **LIGHT by default.** Boards and proofs render light-first (dark is a test surface,
   not the default canvas). Dark-mode moratorium is in effect portfolio-wide.
6. **Verify by looking.** A rendered PNG that "should" show the mark proves nothing until
   you view it. HTTP 200 / "file exists" is not verification.

---

## The Pipeline

### 1. Brief intake
Pin down, in a few lines (don't menu the user — bring the read, they correct):
- **Brand + one-line essence.** What is it, who is it for.
- **Audience** and the register (premium/technical/warm/institutional...).
- **3-4 north-star adjectives** the mark must feel like.
- **Palette** (or "open"), and any hard constraints (existing wordmark, color it lives in).
- **Where it lives:** app icon, favicon, nav lockup, print, merch. This sets the role system in step 5.

Write the brief to the working dir as `BRIEF.md` so every later step reads from one source.

### 2. DIVERGE — image-gen across style lanes
Generate broadly BEFORE converging. Run **3-4 style lanes** (e.g. geometric/minimal,
organic/hand, monogram/letterform, emblem/badge). For each lane, generate a small batch.

- **Tools:** higgsfield MCP — `mcp__higgsfield__generate_image`,
  `mcp__higgsfield__generate_image_seedream`, `mcp__higgsfield__generate_image_reve`; and/or
  the **`higgsfield-operator`** skill for batches.
- **Optionally** add a few SVG hand-marks as a control lane — but expect them to read
  stiffer than the generated ones. That contrast is the lesson, live.
- Save every candidate to `candidates/` with a lane prefix.

### 3. Comparison board -> PNG
Build a **light HTML board**: each candidate shown on a light chip, a dark chip, and an
icon-size (16-32px) chip, side by side, labeled by lane.

- Build the HTML in the working dir (`board.html`).
- **Render to PNG via headless Chrome** for sharing (e.g.
  `chrome --headless --screenshot=board.png --window-size=1600,1200 board.html`, or the
  `browse` / playwright tooling).
- **Look at the PNG.** Verify the marks actually rendered before moving on.
- The PNG is the shareable artifact; the HTML stays internal.

### 4. CULL — iris + the small-size tests
Bring in taste and run the gates.

- **Tool:** the **`iris`** design agent (`iris-design-guardian` / `/iris`). Grade the board
  against her rubric; lead with what works; name the two weakest and the fix.
- Apply the hard gates per candidate: **16px legibility**, **mono**, **knockout**,
  **flat-color** (kill anything that only survives on a gradient).
- Cut to a shortlist of 2-3 real contenders.

### 5. CONVERGE — a small system with roles
Not one mark — a small **system** with explicit roles:
- **App icon** (works in a rounded-rect, reads at 16px, filled/high-contrast).
- **Standalone mark / lockup** (nav, print, the "full" signature).
- **Reserve variant** (mono, single-color, favicon, watermark).

State which candidate plays which role and why. This is the deliverable's spine.

### 6. VECTORIZE the winner -> production SVG
Now, and only now, go to clean vector.

- Trace/redraw the chosen generated mark into a **production SVG**: optimized paths,
  correct `viewBox`, `currentColor` where it should theme, snapped to pixel grid.
- Re-run the 16px / mono / knockout proofs on the VECTOR (raster winners can fall apart
  when cleaned up). If it breaks, fix the vector or fall back to the next contender.

### 7. Cut the full set — icon-designer + voz
- **Icon system:** the **`icon-designer`** skill — build the cohesive app-icon set / glyph
  family off the vectorized mark (stroke weight, grid, sizes 16/24/32, mono variants).
- **Wordmark + naming voice:** **`voz`** (agent/skill) for the wordmark, tagline, and any
  naming so type and voice match the mark.
- **Package deliverables as PNG/PDF** (plus the source SVG for the repo). Never ship HTML
  to a third party.

---

## Lessons (RETRO, id8Labs instrument family, locked 2026-09-24)

From the first full run, the owner's signal only:

- **Never pre-cull for the client.** Both agents cut the bolt-in-dial (GD3) as
  "generic"; the user loved it and it is in the locked family. Show the WHOLE field,
  let the client pick, and cull only among what they kept. The CULL step narrows
  the client's picks, it does not replace them.
- **The deliverable can be a family, not one mark.** the user picked a family of
  marks sharing one construction (one ring, one tick rhythm, one orange) with
  roles. Offer that shape when a brand has several surfaces.
- **Prompts beat engines.** The engine A/B (`ab-engines.png`) moved less than the
  prompt did. Spend iteration on the prompt. Higgsfield MCP was broken (it sent a
  literal `${HF_API_KEY}`); OpenAI gpt-image-2 worked (org limit 5 images/min).
- **Vectorize into ONE parametric generator**, not hand-traced files: shared
  system constants, letters outlined from the real font (fontTools, no font
  dependency), every piece a function. Lock it with a byte-for-byte check that
  the generator still reproduces the locked SVGs.
- **Two tiers.** The clean vector is the small tier (under 64 px); build an
  ENGRAVED large tier (over 256 px) that wraps the untouched clean piece in finer
  apparatus. The raster picks' detail lives there, not in the favicon.
- **A rollout plan and a one-page status view** after the lock kept a multi-phase
  rollout legible across sessions. Ship the site first: the old mark is what the
  public sees until then.

## Output

- `BRIEF.md`, `candidates/`, `board.html` + `board.png`, the shortlist, the role system,
  the production `.svg`(s), the icon set, and a **PNG/PDF deliverable pack**.
- A 5-bullet summary: the winner, its role system, what iris flagged, the small-size proof
  result, and where the files live.

## Toolbelt (who does what)

| Step | Tool / Agent |
|------|--------------|
| Diverge (image-gen) | higgsfield MCP (`generate_image` / `seedream` / `reve`), `higgsfield-operator` skill |
| Board render | headless Chrome / `browse` / playwright -> PNG |
| Cull + taste | `iris` (`iris-design-guardian`, `/iris`) |
| Icon set | `icon-designer` skill |
| Wordmark + naming | `voz` |
| Vectorize | trace/redraw to clean SVG (verify at 16px/mono/knockout) |
