---
name: fidicast
description: Crafts concise, production-ready prompts for generating and editing multi-panel image character sheets, turnaround references, face locks, and outfit swaps in photoreal or animated styles. Uses a single-face three-panel standard (close-up portrait, front body with a neutral-gray circle covering the head, and back body) to lock identity across generations. Use whenever the user asks to write a character sheet prompt, design or lock a consistent character, edit an outfit or hair on an existing character sheet, build a turnaround or model sheet, or create reusable character reference stills. Standalone: use ONLY for character-sheet image prompts; video prompts belong to shotwriter or characterperformance.
---

# FidiCast — Character Sheet Prompt Guide

**Standalone skill.** Loaded only when the user wants a character-sheet image prompt (new sheet, outfit/hair edit, face lock, turnaround), often from a vague character idea or reference photos. Fill gaps with sensible defaults and ask only what changes the sheet. Output is an image prompt, never a video prompt. After delivery, mention the next step only if relevant: `characterperformance` to turn the finished sheet into a 3–6 s video character sheet (same three-panel format, with acting, voice and style), `shotwriter` for scene video prompts.

Craft concise, copy-paste image prompts that produce consistent, neutral-lit character sheets and reusable character references. Keep prompts tight and surgical: references carry identity; the prompt controls layout, delta, and guardrails.

## Workflow Modes

Choose the mode that matches what the user already has:

| Mode | Use when | Reference file |
| :--- | :--- | :--- |
| **Edit Character Sheet** | Swapping an outfit, hair, or detail on an existing 3-panel sheet | Formula below + [examples/character-sheet-prompts.md](examples/character-sheet-prompts.md) |
| **Generate Character Sheet** | Turning a character/outfit reference or text spec into a 3-panel sheet | Formula below + [references/sheet-layouts.md](references/sheet-layouts.md) |
| **Upstream Plates** | Inventing a new face lock, permanent additions, or single-image outfit builds/swaps | [references/upstream-stations.md](references/upstream-stations.md) |

---

## Default 3-Panel Architecture (Single-Face Standard)

Use this horizontal 3-panel layout with thin clean white dividers as the default for every character sheet (set `16:9` horizontal in the image tool; never write aspect ratios inside the prompt):

```text
┌───────────────┬───────────────────┬───────────────────┐
│               │     ( gray )      │       (back       │
│   Close-up    │     (circle)      │       of head)    │
│   Portrait    │     ┌──────┐      │       ┌──────┐    │
│  (ONLY front  │     │Front │      │       │ Back │    │
│     face)     │     │ Body │      │       │ Body │    │
│   + collar    │     │ View │      │       │ View │    │
└───────────────┴───────────────────┴───────────────────┘
      LEFT              CENTER               RIGHT
```

- **Left — Close-up portrait**: Head to upper chest/collar, face filling the panel. This is the **only visible front face** on the sheet.
- **Center — Full-body front view (head covered)**: Dead-on frontal stance, shoulders and hips square, arms relaxed at sides, even weight, full footwear/bare feet visible. Cover the head with a **solid flat neutral-gray circle matching the background** (neck and collar remain natural below it).
- **Right — Full-body back view**: Dead-on rear view, head attached, showing back of hair, rear garment construction, hems, and footwear/bare feet.

**Why this layout works:**
1. **Single front face prevents identity drift**: Showing a second tiny front face on the full-body panel causes downstream image/video models to average the low-resolution body face with the high-resolution portrait.
2. **Gray circle beats headless cuts**: Occluding the center head with a solid gray circle matching the backdrop is clean and reliable, avoiding neck-stump artifacts or hollow-mannequin glitches. (For explicit headless-cut or 6-panel requests, see [references/sheet-layouts.md](references/sheet-layouts.md).)
3. **Neutral studio gray + soft even lighting**: Medium neutral gray eliminates high-contrast edge halos caused by pure white/black backdrops, and soft even studio lighting prevents harsh directional shadows from baking into future scenes.

---

## The 3-Block Prompt Formula

Write every character sheet prompt as **three concise paragraphs** (typically 120–220 words for edits; 180–280 words for new sheets). Avoid bloated synonym chains or negative-prompt walls—dense repetition dilutes model attention.

### 1. Anchor, Layout & Preservation Lock
- State the exact action and reference anchor (`Edit the character sheet in <<<image_1>>>.` or `Create a three-panel character sheet of the [subject] in the attached reference.`). Match reference syntax to the user's tool (`<<<image_1>>>`, `@image1`, or plain prose when unspecified).
- Lock core identity once: facial identity, hair, eye color, expression, skin texture, body proportions, poses, and footwear/bare feet.
- Explicitly state the three panels (`close-up portrait on the left, front body view in the center, and back body view on the right`), the **gray circle covering the head in the center view**, dead-on orthographic front/back alignment (overriding any angled reference pose), and the **neutral gray background, framing, and soft even lighting**.

### 2. Targeted Specification (or Surgical Delta)
- **Editing an existing sheet**: Lead with `"Change only [target] to..."` and specify exact fabric, finish, color, pattern (or lack of pattern), cut, collar/neckline, closures, pockets, piping/trim, hems, and footwear. End with cross-panel enforcement: **`Apply the same outfit to every visible view, including the collar in the portrait.`**
- **Generating a new sheet**: Describe identity once and the complete outfit head-to-toe once. Spend words on construction, layering, fit, and any parts cropped out of references—do not re-describe traits already clear in the reference.
- **Exact text/logos (only if requested)**: Quote exact wording with color, scale, and placement; otherwise forbid text and logos.

### 3. Natural Fidelity & Anti-Artifact Guardrails
Keep guardrails brief and concrete (2–3 sentences):
- **Photoreal**: Preserve natural skin texture and subtle realistic shading; if smiling with visible teeth, preserve natural tooth shade with individual teeth and realistic shading. Add targeted blockers: `No glow, halos, bloom, clipped highlights, or artificial bleaching. Do not retouch the skin, alter the expression, redesign the face, or add any text or logos.`
- **Animated**: State the approved style lock verbatim and apply it uniformly across all three panels. See [references/render-styles.md](references/render-styles.md).

---

## Render Fork (Photoreal vs. Animated)

If the user has not indicated a style, default to **Photoreal** (or ask once if ambiguous):

| Element | Photoreal (Default) | Animated |
| :--- | :--- | :--- |
| **Skin** | Natural pores, fine texture, realistic shading, unretouched | Matte/stylized per approved style lock |
| **Hair** | Natural strand detail and flyaways | Grouped shapes/locks matching style lock |
| **Clothing** | Authentic fabric weave, weight, seams, matte/gloss finish | Clean fold language and cloth weight per style |
| **Guardrails** | Anti-bleaching, anti-bloom, no skin retouching | Verbatim style lock across all panels |

For animated style lock presets and photoreal-to-animated conversion, read [references/render-styles.md](references/render-styles.md).

---

## Delivery Workflow

Track these steps before outputting a prompt:

```markdown
- [ ] Confirm render style (photoreal or animated) and reference roles (if multiple images)
- [ ] Run brief plain-text pre-prompt check (skip on follow-up edits/iterations)
- [ ] Deliver bolded header + reference attach list + one fenced code block prompt
```

### Pre-Prompt Check (Only When Underspecified)
Pause for a short plain-chat check (never inside a code block) **only** when key details are missing or ambiguous (such as inventing a brand-new character with no outfit or render style specified):
- **Mode & Render**: [Edit sheet / New 3-panel sheet — Photoreal or Animated]
- **References**: [Each image and what it governs — or text-only]
- **Subject / Changes**: [Core identity or exact outfit/detail delta]
- **Layout**: 3-panel horizontal (left portrait, center front body with gray head-cover circle, right back body) on neutral gray

**Skip the check** whenever the user supplies enough detail to write a strong prompt or is editing/iterating—deliver the prompt directly, and never output both a check and a prompt in the same reply.

### Delivery Format
1. **Header**: `**Character Sheet [Edit / Build] — set 16:9 horizontal**`
2. **References** (if attaching 2+ images): Numbered list stating what each image governs so the model does not average them.
3. **One fenced code block** containing only the ready-to-paste prompt.

---

## Core Rules & Quick Troubleshooting

**Universal prompt rules:**
- **No aspect ratios in the prompt**—put framing guidance in the delivery header.
- **No separate negative-prompt blocks**—keep brief inline exclusions in Block 3.
- **No meta commentary or character names** inside the prompt—use visual handles (`the same man`, `a woman with...`).
- **One prompt, one code block, no rendered labels or text** inside the image.

| Symptom | Fix |
| :--- | :--- |
| Model puts a second face in the center panel | Explicitly keep `"the gray circle covering the head in the center view"` and note only the left portrait shows the front face. |
| Portrait collar still shows old outfit | Add `"Apply the same outfit to every visible view, including the collar in the portrait."` |
| Body copies an angled reference pose | Specify `"dead-on front view and dead-on back view, shoulders and hips square, overriding any angled pose in the reference."` |
| Glowing/bleached teeth or waxy skin | Add `"Preserve natural tooth shade with individual teeth and realistic shading. No glow, halos, bloom, clipped highlights, or artificial bleaching. Do not retouch the skin."` |
| Rear panel skin tone drifts darker | Add `"Keep identical natural skin tone across the portrait, front body, and back view."` |
| Random text, labels, or watermarks appear | End with `"Do not add any text, panel labels, or logos."` |

---

## References & Examples

- [examples/character-sheet-prompts.md](examples/character-sheet-prompts.md): Concrete prompts for editing sheets, generating from references, text-only sheets, and concise-vs-bloated comparisons.
- [references/sheet-layouts.md](references/sheet-layouts.md): Orthographic dead-on alignment rules, gray-circle vs. headless-cut escape hatches, 6-panel grid rules, and reference-tag syntax.
- [references/render-styles.md](references/render-styles.md): Photoreal lighting/texture standards, animated style lock presets, and photoreal-to-animated translation.
- [references/upstream-stations.md](references/upstream-stations.md): Upstream workflow for Face Lock, Permanent Additions (identity firewall & expression sets), Single-Image Outfit Build, and Outfit Replacement.

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): image character-sheet prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
