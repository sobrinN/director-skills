# Prompt Block Templates (Forms 1–4)

## Contents
- [Placeholder Notation](#placeholder-notation)
- [Forms 1–3: Full Director Spec Blocks](#forms-13-full-director-spec-blocks)
  - [Intro Paragraph & Mouth Lock Sentences](#intro-paragraph--mouth-lock-sentences)
  - [Style & Technical Prefix (Medium-Adaptable)](#style--technical-prefix-medium-adaptable)
  - [No On-Screen Text & Critical Blocks (Max 4)](#no-on-screen-text--critical-blocks-max-4)
  - [Reference Lines, Geometry Map & First Frame](#reference-lines-geometry-map--first-frame)
  - [Lens, Camera, Light, Atmosphere, Action, Physics, Acting, Audio & Locks](#lens-camera-light-atmosphere-action-physics-acting-audio--locks)
- [Forms 1–3: Cinematic Prose & Compact Visual-Only Templates](#forms-13-cinematic-prose--compact-visual-only-templates)
- [Form 4: Subject & Object Swap Templates](#form-4-subject--object-swap-templates)
  - [Form 4 — Object / Product / Prop Swap (Cinematic Prose)](#form-4--object--product--prop-swap-cinematic-prose)
  - [Form 4 — Subject / Character Swap (Cinematic Prose)](#form-4--subject--character-swap-cinematic-prose)
  - [Form 4 — Full Director Spec (Long-Context Directors)](#form-4--full-director-spec-long-context-directors)
  - [Form 4 — Compact Visual-Only (Wan VACE / Short-Prompt Editors)](#form-4--compact-visual-only-wan-vace--short-prompt-editors)
- [MAGI-1 Chunked Timeline Template](#magi-1-chunked-timeline-template)

---

## Placeholder Notation

Replace bracketed tokens according to the chosen model adapter before delivery:
- `{VIDEO}` → `@Video1` (Seedance/Kling Omni) · `the attached motion transfer video` (Genjutsu) · `the source video` (Gemini/Runway) · `[Video 1]` (Universal) · omit in Wan/MAGI.
- `{IMG_N}` → `@ImageN` (Seedance/Kling) · `<<<image_N>>>` (Genjutsu) · `the reference image` / `reference image N` (Gemini/Runway) · `[Image N]` (Universal) · omit in Wan/MAGI.
- `{HANDLE}` → Short visual identifier, never a proper name (e.g., `the pink-haired woman`, `the matte-black espresso thermos`, `the armored robot`).

---

## Forms 1–3: Full Director Spec Blocks

Use this ordered sequence for Higgsfield Genjutsu and complex multi-performer Seedance 2.0 / Kling Omni productions (target 700–1,200 words). No prose between blocks; no aspect ratio; no separate negative-prompt block.

### Intro Paragraph & Mouth Lock Sentences

**Form 1 (Body Copy):**
```text
1 continuous shot. Total [N] seconds. No cuts, no transitions, no dissolves. Real-time throughout — no slow motion, no overcranking, no ramping, no speed change anywhere in this take. {VIDEO} controls every performer's movement and timing and the camera's movement — nothing else; identity, wardrobe, location, and lighting come exclusively from the reference images and description below. [Mouth Lock sentence.]
```

**Form 2 (Camera Copy):**
```text
1 continuous shot. Total [N] seconds. No cuts, no transitions, no dissolves. Real-time throughout — no slow motion, no ramping, no speed change anywhere in this take. {VIDEO} controls the camera's movement only — not the people, not their movement, not the location, not the lighting. [Mouth Lock sentence.]
```

**Form 3 (Body Copy, New Camera):**
```text
1 continuous shot. Total [N] seconds. No cuts, no transitions, no dissolves, no whip-transitions. Real-time throughout — no slow motion, no overcranking, no ramping, no speed change anywhere in this take. {VIDEO} controls body movement and timing only — its camera is ignored completely and the camera here is built fresh. [Mouth Lock sentence.]
```

**Mouth Lock Sentences (choose one verbatim):**
- **Closed**: `HARD LOCK: nobody in this video speaks, sings, mouths, or forms a single word at any point — mouths stay closed or subtly parted for breathing only, from the first frame to the last.`
- **Exact Words**: `HARD LOCK: the only words spoken are the exact words spoken in {VIDEO}, listed verbatim in THE SCRIPT below, by the character in the same role — nothing added, changed, or translated, and every other mouth stays closed.`
- **Match the Mouth**: `HARD LOCK: mouths follow the mouth movement in {VIDEO} exactly, matching the same shapes at the same moments, and nothing else is ever mouthed.`

### Style & Technical Prefix (Medium-Adaptable)

**Default — Live-Action Photorealism:**
```text
Style: photorealistic live-action cinema, organic large-format film grain and subtle halation, high dynamic range. Not a 3D render, not a game cutscene, not cel-shaded animation.
Operating style: tactile in-camera realism, grounded documentary closeness, authentic photochemical rendering.
Texture & Skin: matte non-reflective surfaces, lived-in fabrics, pore-level skin realism with natural asymmetry and subtle sweat sheen where active, no plastic smoothing or digital gloss.
Technical: real-time 24fps, natural 180-degree shutter (1/48s exposure) with genuine photographic motion blur smoothly bridging frames. No flicker, no warping, no morphing, no ghosting, no frame-interpolation stutter. [If handheld: All camera shake comes from a real operator carrying physical weight, never from dropped or choppy frames.]
```

**Alternative — Stylized / Anime / 3D / Claymation (use whenever user requests a non-photorealistic target):**
```text
Style: [exact target medium from reference — e.g., high-budget 2D cel-shaded anime / tactile stop-motion claymation / feature-film stylized 3D CG], strictly matching the rendering finish, line weight, shading, and material palette of {IMG_1}. Never drift back into live-action video textures from {VIDEO}.
Technical: real-time timing matching {VIDEO}, clean temporal coherence across every frame, consistent linework/material texture, no melting outlines, no flickering textures, no ghosting.
```

### No On-Screen Text & Critical Blocks (Max 4)

Always include the text lock first (does not count toward the 4 scene-specific CRITICAL blocks):
```text
NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, subtitles, auto-captions, titles, watermarks, logos, timecode, UI overlays, social-media icons, or floating characters. Clean frame from first frame to last.
```

Select up to **four** CRITICAL blocks in this order:

1. **Role Assignment (Forms 1 & 3) or Camera Match (Form 2)**
   - *Multi-performer*:
     ```text
     ROLE ASSIGNMENT — CRITICAL: {VIDEO} contains [count] performers. {HANDLE_1} takes the part of the performer starting on the [LEFT] of {VIDEO} and matches their movements exactly — same moves, order, landmarks, and timing. {HANDLE_2} takes the part of the performer starting on the [RIGHT] and matches theirs exactly. [If performers cross: Each follows their assigned performer continuously through every crossing.] Assignments never swap at any point in the [N] seconds.
     ```
   - *Single performer*:
     ```text
     MOTION MATCH — CRITICAL: {HANDLE} matches the movement of the performer in {VIDEO} exactly — same moves, order, spatial travel, and timing, from first frame to last.
     ```
   - *Form 2*:
     ```text
     CAMERA MATCH — CRITICAL: the camera matches the camera path in {VIDEO} exactly — every move, speed, height, and framing shift at the exact same moments. Nothing else from {VIDEO} appears.
     ```

2. **Individuality (2+ Performers, Forms 1 & 3)**
   ```text
   INDIVIDUALITY — CRITICAL: within their assigned parts, each performer moves as a distinct individual — never cloned, never unnaturally mirrored. {HANDLE_1} [contrasting weight/timing quality, e.g., sits slightly behind the beat, low grounded weight, generous follow-through]. {HANDLE_2} [contrasting quality, e.g., hits shapes crisp and early, tighter stops, upright shoulder carriage]. Distinct knee bend, head tilt, hair swing, breath timing, and facial attitude at every instant. [If reference is in unison: Where {VIDEO} moves in unison, they hit the shared shape together while preserving subtle individual micro-timing, head angle, and limb tension.]
   ```

3. **Population Lock**
   ```text
   POPULATION LOCK — CRITICAL: [location] is completely empty of extra people — no [name likely intruders for this location, e.g., passersby, sunbathers, commuters, crew, distant silhouettes]. Exactly [count] [people/performers] exist in frame from first frame to last.
   ```

4. **Mouth Lock Enforcement**
   - *Closed*:
     ```text
     NO SPEAKING — CRITICAL: nobody speaks, mouths, sings, lip-syncs, or forms syllables. No jaw articulation forming words, no counting under the breath. Mouths stay closed or subtly parted for breath only; natural expressions, smirks, or focused tension are welcome — nothing reading as speech.
     ```
   - *Exact Words*:
     ```text
     THE SCRIPT — CRITICAL: these are the only words spoken, verbatim from {VIDEO}, in the same order and timing by the assigned speaker. Nothing improvised, added, paraphrased, or skipped. [If non-English: Every word is spoken in [language] with native pronunciation.]
     1. {HANDLE_1}: "[exact words]"
     2. {HANDLE_2}: "[exact words]"
     Only the active speaker's mouth forms words; every other mouth stays closed or at rest.
     ```
   - *Match the Mouth*:
     ```text
     MOUTH MATCH — CRITICAL: each performer's mouth matches the exact mouth openings, closures, and shapes of their assigned performer in {VIDEO} at the exact same moments. Where the driving performer's mouth is closed, theirs stays closed.
     ```

### Reference Lines, Geometry Map & First Frame

Keep Reference Lines lean—never re-describe facial features already visible in the image. Mention a garment only if it drives new secondary physics (e.g., long coat, loose sleeves, heavy jewelry).

```text
{IMG_1} — {HANDLE_1}. Identity, hair, and full outfit exactly as shown. THIS SCENE: [starting position], performing the [left/sole] part, [individual quality].
{IMG_2} — {HANDLE_2}. Identity, hair, and full outfit exactly as shown. THIS SCENE: [starting position], performing the [right] part, [individual quality].
{IMG_3} — the location: [ground material, key landmarks, time of day]. Controls geography, materials, and light direction only. Unpopulated.

GEOMETRY MAP: [performers] staged on [surface] relative to [landmarks], preserving the relative spacing of {VIDEO}. Depth planes: [foreground ground], performers sharp in mid-ground, [receding background], [far horizon].

FIRST FRAME: [performers] already mid-move at frame one, hair and fabric already in motion, camera already in motion (matching {VIDEO} or active Form 3 move). No empty establishing frame, no static freeze.
```

### Lens, Camera, Light, Atmosphere, Action, Physics, Acting, Audio & Locks

```text
LENS LOCK = [Form 1: matched FOV of {VIDEO}, held with no zoom] / [Forms 2–3: e.g., 84° (22mm) wide, held for all [N] seconds; no zoom or focal drift — size changes happen only by physical camera travel; no telephoto compression and no fisheye barrel distortion].

CAMERA: [Form 1: matches {VIDEO} exactly] / [Form 2: follows {VIDEO} path while new action hits key camera marks] / [Form 3: specific motivated moves tied to body hits, operator footing on the ground, cant range, never settling into a robotic orbit].

LIGHT AND COLOUR: lit only by [natural/practical sources — describe direction, quality, temperature; never name studio fixtures]. Shadows cast consistently across [ground]; [highlights/flare]. Palette balance: ~[60]% [source colour], ~[25]% [source colour], ~[15]% [source colour].

ATMOSPHERE: continuous full-frame air density from foreground to far plane (no artificial fog banks, volumetric god rays, or smoke plumes unless physically motivated). [Wind/air movement affecting hair, sleeves, dust, and surface debris.]

ACTION TIMING: unbroken [N]-second take with four live motion layers — assigned choreography from {VIDEO}, individual micro-behavior, ambient environment motion, and camera travel. [Form 2: write timecoded beats staged to the copied camera path.]

PHYSICS: real gravity, inertia, and bodyweight rewritten for [new ground surface] and [new wardrobe]. [How ground yields/reacts to each footplant], [ankle/knee absorption], [debris/water/dust kicked up], secondary lag on hair and loose fabric, grounded contact shadows beneath every foot.

ACTING: natural blinking, active brows, realistic breathing and exertion in chest/shoulders, mouths strictly obeying the Mouth Lock (never contradicting closed-mouth lock with open-mouth speech cues), individual facial reactions.

AUDIO [omit for Wan / MAGI]: [Closed: fully diegetic — footfalls on named surface, fabric rustle, jewelry/prop contact, realistic breath, ambient environment. No dialogue, no singing, no vocalizations, no music, no score, no beat, no percussion, no rhythm track, no ambient pad, no off-frame voices.] / [Exact Words: diegetic ambience plus each line restated verbatim with pace/emphasis matching {VIDEO}; no extra dialogue or music.] / [Original Audio Only when requested: use {VIDEO}'s audio exclusively with zero generated foley, ambience, or music.]

LOCKS: identity and wardrobe locked to references; role assignment locked; lens and real-time 24fps locked; unbroken take; population count locked; mouth state locked; audio rule locked; zero on-screen text.
```

---

## Forms 1–3: Cinematic Prose & Compact Visual-Only Templates

### Cinematic Prose (150–400 words — Seedance, Kling, Gemini Omni Flash, Runway, Universal Default)
```text
One continuous real-time [N]-second shot with no cuts, speed changes, or on-screen text. Use {IMG_1} for {HANDLE_1}'s exact appearance, hair, and outfit [and {IMG_2} for {HANDLE_2}]. {VIDEO} controls [Form 1: body movement, timing, and camera path / Form 2: camera movement only / Form 3: body movement and timing only, ignoring its original camera] — nothing else from {VIDEO} (neither original faces, clothes, setting, nor lighting) appears. [If 2+ performers: {HANDLE_1} takes the LEFT performer's part and {HANDLE_2} takes the RIGHT performer's part, never swapping, with distinct individual timing and weight.]

Set the scene in [new location/world from {IMG_3} or description], completely empty of extra people ([exact count] people total). [Lens + Camera description: matched to {VIDEO} or rebuilt motivated handheld moves.] Lit solely by [light direction, quality, temperature] casting grounded shadows across [surface]. Physical weight and inertia react authentically to [new ground surface] with real footplant contact shadows, kicked-up [surface detail], and trailing motion on hair and fabric.

[Mouth Lock sentence.] [If audio-capable: Fully diegetic audio — footfalls on [surface], rustling fabric, breathing, and [ambient environment]; no music, no score, no invented speech.]
```

### Compact Visual-Only (60–140 words — Wan 2.2 Animate / VACE)
*Never describe driving choreography; never include audio/music/speech-sound words; strip redundant facial descriptions.*
```text
[Shot framing, e.g., Full-body tracking shot], [lighting direction & quality, e.g., low golden-hour side light], [style, e.g., photorealistic 35mm cinema / cel-shaded anime]. {HANDLE} wearing [key tactile fabric/material textures that drive physics, e.g., heavy distressed leather jacket and loose denim] moving across [new environment & ground surface]. Subtle ambient motion in the background: [wind rippling fabric and hair, drifting dust, swaying foliage, water reflections]. Grounded contact shadows beneath every footstep, natural fabric inertia, crisp micro-textures, film grain, no on-screen text.
```

---

## Form 4: Subject & Object Swap Templates

Use Form 4 whenever replacing a person, creature, product, prop, or vehicle **inside** an existing video while keeping the rest of the clip untouched.

### Form 4 — Object / Product / Prop Swap (Cinematic Prose, 150–320 words)
```text
Surgical in-video object replacement on {VIDEO} for the full [N] seconds, continuous real-time take, zero cuts, zero on-screen text. Replace ONLY [exact original target with screen position and anchor — e.g., the green glass soda bottle held in the right hand of the woman on the left] with the exact [replacement object handle] shown in {IMG_1} (preserving its exact shape, proportions, label/logo geometry, colors, and material finish).

SCENE PRESERVATION: every other element of {VIDEO} stays completely unchanged — identical camera movement, framing, lens depth of field, background, lighting, color grade, film grain, people, expressions, wardrobe, and original mouth movement.

TRAJECTORY, GRIP & OCCLUSION: the replacement object follows the exact 3D position, rotation, tilt, and velocity of the original object from frame one to last. [If held/touched: The holder's fingers, thumb, and palm wrap naturally around the replacement object's surface with physically accurate contact indentation and zero clipping or pass-through.] Every foreground occluder (fingers, sleeves, hair, foreground props, passing people) remains cleanly in front of the replacement with sharp natural edges.

OPTICAL & MATERIAL INTEGRATION: discard the reference image's studio background and lighting completely. Re-light the replacement strictly using the scene lighting of {VIDEO} — matching key light direction, color temperature, ambient color spill, [surface reflections/specular highlights matching material: glass/metal/matte paper], accurate cast shadow and contact shadow onto the [hand/table/floor], matching shutter motion blur during movement, matching lens focus/bokeh, and matching sensor grain. [Audio-capable models: Preserve the original audio of {VIDEO} completely unchanged (or: keep original dialogue/ambience intact, adapting only the brief contact sound of the replacement material).]
```

### Form 4 — Subject / Character Swap (Cinematic Prose, 180–380 words)
```text
Surgical in-video subject replacement on {VIDEO} for the full [N] seconds, continuous real-time take, zero cuts, zero on-screen text. Replace ONLY [exact original target — e.g., the man in the grey hoodie standing on the RIGHT] with {HANDLE} from {IMG_1} (exact identity, hair, and full outfit as shown).

SCENE & CAST PRESERVATION: the entire environment, background, camera movement, lens, color grade, lighting, and every other person and object in {VIDEO} remain completely unchanged. Do not alter unswapped people's faces, clothes, or actions.

POSE, TRAJECTORY & OCCLUSION: {HANDLE} inherits the exact body posture, limb timing, gaze direction, foot placement, and spatial path of the replaced subject from first frame to last [note honest scale adaptation if height/build differs slightly, keeping feet firmly planted on the exact same floor plane]. All foreground occluders (other people crossing in front, furniture, props, railings, shadows) pass cleanly in front of {HANDLE} without haloing or edge bleed.

OPTICAL & PHYSICAL INTEGRATION: discard the reference photo's original lighting and background. Re-light {HANDLE} strictly with the light sources of {VIDEO} — matching key direction, rim light, shadow density, ambient bounce on skin and fabric, grounded contact shadows under both feet, matching motion blur, depth-of-field softness, and film grain. Hair and loose clothing from {IMG_1} react naturally to the movement's inertia and any wind present in {VIDEO}.

MOUTH & AUDIO LOCK: [Closed / Exact Words / Match the Mouth — matching original speaker rules so unswapped speakers stay untouched and {HANDLE} obeys the confirmed mouth state.] [Audio-capable models: Preserve the original audio track and unswapped voices of {VIDEO} unchanged; generate no added music or invented dialogue.]
```

### Form 4 — Full Director Spec (Long-Context Directors like Genjutsu / Complex Seedance)
Structure the swap using the same rigid block cadence:
1. **Intro Paragraph**: Continuous `[N]`-second real-time edit; `{VIDEO}` controls the entire scene, camera, lighting, timing, and untouched cast; ONLY `[target]` is replaced by `{IMG_N}`; verbatim Mouth Lock sentence.
2. **NO ON-SCREEN TEXT — CRITICAL**.
3. **CRITICAL BLOCKS (max 4)**:
   - `SWAP TARGET & BINDING — CRITICAL` (unambiguous original target + 1:1 replacement binding + trajectory/scale lock).
   - `SCENE PRESERVATION — CRITICAL` (background, camera, lens, unswapped people/props locked unchanged; exact population count unchanged).
   - `OCCLUSION & CONTACT — CRITICAL` (foreground elements, fingers/grips, reflections, cast and contact shadows).
   - `MOUTH LOCK — CRITICAL` (Closed / Exact Words / Match the Mouth / Original Speakers Unchanged).
4. **REFERENCE LINE**: `{IMG_N} — {HANDLE}. Exact appearance/material/label as shown. Strip original photo lighting and backdrop.`
5. **OPTICAL INTEGRATION**: Key direction, color temperature, specular/diffuse response, shutter motion blur, focus plane, grain match.
6. **PHYSICS & SECONDARY MOTION**: Weight/material reaction (liquid slosh, fabric drag, hair lag, surface contact).
7. **AUDIO** (if audio-capable) + **LOCKS** (short summary).

### Form 4 — Compact Visual-Only (Wan VACE / Short-Prompt Editors, 60–110 words)
```text
Seamless video edit preserving the exact original scene, camera motion, lighting, and background. Replace only [original target + position] with [replacement handle + key surface/material details, e.g., matte ceramic white coffee cup with gold rim]. Exact trajectory, grip contact, and foreground finger occlusion preserved. Re-lit naturally by the scene's [warm window light / cool overhead fluorescent], matching cast shadows, contact shadow, specular reflections, motion blur, depth of field, and film grain.
```

---

## MAGI-1 Chunked Timeline Template

Divide into 1–3 second chunks (~24–72 frames each). Maintain smooth causal continuity across boundaries; omit all audio directives.

```text
[0–2s]: [Establish initial state, subject/swap anchor, camera vector, lighting, and ongoing movement matching the initial trajectory.]
[2–4s]: [Continue momentum smoothly from 2s: specify kinetic transition, secondary fabric/hair inertia, consistent lighting and occlusion, camera vector.]
[4–6s]: [Resolve movement with natural deceleration and grounded weight, maintaining identical subject/object identity, shadows, and scene continuity.]
```
