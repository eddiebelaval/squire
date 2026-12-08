---
name: shader-lab
version: 1.0.0
description: |
  The id8Labs Shader Lab. When the user wants to EXPLORE A VISUAL DIRECTION and see
  it before committing -- a shader, an emblem, a material, a graphics treatment,
  an animation look -- build a live, self-contained WebGL (Three.js) lab that
  renders N distinct examples he can flip between, screenshot each against the
  REAL render (never describe blind), and deliver the images so they pick visually.
  Then iterate on the winner in the same lab. Born 2026-08-29 turning the flat,
  geometric zodiac emblem into real fragment-shader options (crystal, holographic,
  plasma, nebula, liquid brass). Use when: "shader lab", "id8labs shader lab",
  "gem lab", "show me options", "let me see it visually", "what other shaders",
  "make me variations to look at", "prototype the look".
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Grep
---

# The id8Labs Shader Lab

**One promise: the user SEES the options, at real fidelity, before they pick.** Words
lose to a screenshot. Build the thing, render it, show it.

## The loop (this is the whole skill)

1. **Take the brief.** What are we exploring (the subject) and how many variations
   (default 5). If the subject has an existing look in the app, note it as
   variation 1 ("current") so the jump is legible.

2. **Build one self-contained HTML lab.** Three.js via CDN import map (opened in a
   real browser, so the CDN loads -- this is NOT an Artifact, deliver raw `.html`
   via SendUserFile per the house rule). One subject shown large (or a
   grid), a row of **buttons**, one per variation, that swap the material/shader/
   geometry live, plus a title and a one-line description per variation. Save it to
   `<project>/docs/<name>-lab.html` so it is durable and recallable.

3. **Serve it over HTTP.** Playwright BLOCKS `file://`. Run
   `python3 -m http.server <port> --directory <docs-dir>` (background), then drive
   `http://localhost:<port>/<name>-lab.html`.

4. **Verify against the real render -- every change, never blind.** Navigate
   playwright (`mcp__playwright-server__*`), read the **console for shader/JS
   errors first**, then for each variation: click its button, screenshot, Read the
   PNG. Tuning a shader you cannot see is how you oscillate (black -> all-white ->
   all-same). Screenshot after every edit. The screenshots land in the session cwd
   (e.g. `<cwd>/<name>.png`) -- Read them there.

5. **Deliver the set.** SendUserFile the screenshots (display: render) with a
   caption naming each variation, AND `open` the html in the user's browser, AND tell
   him the durable path. Give a short read on which you think wins and why.

6. **Iterate on the winner** in the same lab, screenshotting each pass, until he
   locks it. Then, if it ships to an app, scope the port honestly (see below).

## Technical playbook (hard-won)

- **Fragment shaders**: a full-screen quad (`PlaneGeometry(2,2)` + Ortho camera) +
  `ShaderMaterial`, uniforms `iTime`, `iRes`, plus subject colour and a glyph
  texture. Keep a shared HEAD with `hash/noise/fbm`, a `frame()` that centres and
  aspect-corrects UVs, and `rot(a)`. Composite a glyph by drawing it to a canvas
  (brass gradient fill) -> `CanvasTexture` -> sample its `.a` for the mask.
- **Real materials** (glass/gem): `MeshPhysicalMaterial` with `transmission`,
  `ior`, `thickness`, `attenuationColor`/`attenuationDistance`, `iridescence`,
  `clearcoat`. Reflections need an environment: `PMREMGenerator` over a bright,
  colourful equirect canvas (or `RoomEnvironment`).
- **Pitfalls that cost real time:**
  - Transmission gems go **BLACK on a dark background** -- there is nothing bright
    to refract. Fix: a bright colourful env map (NOT shown as background) + a small
    **emissive floor in the object's own colour** so it can never be black. Pull
    transmission just under 1 and shorten `attenuationDistance` so the tint
    survives.
  - An emissive-only material with a **clear diffuse has zero alpha** -> the glow
    never shows. Use `lightingModel:.constant` diffuse = the image (in SceneKit) or
    give the plane real alpha.
  - Iridescence/transmission **wash out colour** -> raise emissive floor + deepen
    the palette to jewel tones for uniform richness.
  - Noise "stars" as `hash(floor(uv))` render as **blocky squares** -> one soft
    point per cell: `smoothstep(r,0,length(fract(uv)-.5 - jitter))`.
  - Bloom blows highlights to white -> raise the bloom **threshold** (~0.9) and
    keep strength low (~0.3); only true glints should bloom.
  - `scene.environmentIntensity` is r163+; in r160 use per-material
    `envMapIntensity`.

## The honest port note (say it before he falls in love)

The best looks -- true refraction, iridescence, raymarched crystal -- are
**fragment/Metal shaders**. iOS **SceneKit cannot do transmission, refraction, or
iridescence natively**. So if a lab winner ships to the app, name the cost up
front: a custom **Metal shader** (SCNProgram / CIFilter / a Metal view) or
RealityKit, not the current SceneKit material. Cabochon and flat-faceted looks
DO port to SceneKit as-is. Pick the target in the lab; scope the port after.

## Output discipline

The lab HTML and screenshots are the deliverable. Do not narrate the shader source
inline -- show the pictures, name the variations, and hand over the file path.

## Companion: shipping the winner

This lab EXPLORES the look. Once the user locks a variation and it ships into a real
product UI, hand off to the **shader-for-interfaces** skill for the port doctrine:
renderer selection (CSS/SVG/Canvas/WebGL/WebGPU), frame-loop + uniform ownership,
DPR/perf budget, accessibility, and the browser acceptance gate. Lab picks the
look; shader-for-interfaces makes it survive in the interface.
