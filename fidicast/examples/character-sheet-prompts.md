# Character Sheet Prompt Examples

## Contents
- [Example 1: Editing an Existing 3-Panel Sheet (Outfit Swap)](#example-1-editing-an-existing-3-panel-sheet-outfit-swap)
- [Example 2: Generating a 3-Panel Sheet from a Character Reference](#example-2-generating-a-3-panel-sheet-from-a-character-reference)
- [Example 3: Generating a 3-Panel Sheet from Text Only (Photoreal)](#example-3-generating-a-3-panel-sheet-from-text-only-photoreal)
- [Example 4: Animated 3-Panel Sheet (Style Lock Applied)](#example-4-animated-3-panel-sheet-style-lock-applied)
- [Concise vs. Bloated Prompt Comparison](#concise-vs-bloated-prompt-comparison)

---

## Example 1: Editing an Existing 3-Panel Sheet (Outfit Swap)

**User request:** Swap the striped pajamas on this 3-panel character sheet to plain pale-blue piped cotton pajamas while keeping everything else identical (using `<<<image_1>>>` tag syntax).

**Character Sheet Edit — set 16:9 horizontal**
1. `<<<image_1>>>` — existing 3-panel character sheet (governs identity, layout, poses, gray head-cover circle, lighting, and background).

```text
Edit the character sheet in <<<image_1>>>. Keep the same man and the same three-panel layout. Preserve his facial identity, curly brown hair, blue eyes, expression, skin texture, body proportions, poses and bare feet. Keep the close-up portrait on the left, front body view in the center and back body view on the right. Preserve the gray circle covering the head in the center view, the gray background, framing and soft lighting.

Change only the pajamas to a plain pale-blue matte-cotton set with no stripes: a relaxed long-sleeved button-front shirt with a notched collar, white buttons, left chest pocket and thin ivory piping, plus matching loose full-length trousers with piped hems. Apply the same outfit to every visible view, including the collar in the portrait.

Preserve the natural white tooth shade visible in the reference, with individual teeth and realistic shading. No glow, halos, bloom, clipped highlights or artificial bleaching. Do not retouch the skin, change the smile, redesign his face or add any text or logos.
```

**Why this works:**
- 164 words, three scannable paragraphs, zero wasted tokens.
- Locks the exact panel roles and the **gray circle covering the center head** so only one front face exists.
- Explicitly propagates the outfit delta into the portrait collar.
- Protects natural teeth and skin with targeted constraints instead of a 300-word negative list.

---

## Example 2: Generating a 3-Panel Sheet from a Character Reference

**User request:** Turn this portrait/outfit reference of a woman into a clean 3-panel character sheet wearing an olive utility jacket, white ribbed tank, straight dark-wash jeans, and worn leather boots.

**Character Sheet Build — set 16:9 horizontal**
1. Attached character reference — governs facial identity, skin tone, hair, and body proportions.

```text
Create a three-panel character sheet of the same woman from the attached reference, composed as one horizontal frame divided into three equal vertical panels by thin white vertical lines on a flat medium neutral-gray studio background with soft, even, shadowless lighting. Keep the close-up front portrait on the left, a dead-on full-body front view in the center, and a dead-on full-body back view on the right. In the center front body view, cover her head completely with a solid flat neutral-gray circle matching the background so the left portrait is the only visible front face; leave the neck and collar natural below the circle.

Preserve her facial identity, dark wavy shoulder-length hair, brown eyes, neutral relaxed expression, natural skin texture, and proportions across all views. Stand her straight with shoulders and hips square to the camera, arms relaxed at her sides, and weight even on both feet in both body panels, overriding any angled pose in the reference. Dress her identically across every visible view—including the jacket collar and tank neckline in the portrait—in a matte olive-green cotton utility jacket worn open with structured chest pockets, a fitted white ribbed tank top, straight-leg dark indigo denim jeans, and scuffed dark brown leather lace-up boots. Show hair fall, rear jacket seam construction, back pockets, and boot heels clearly in the right back view.

Keep identical natural skin tone across the portrait, front body, and back view, with natural skin texture, individual hair strands, and realistic matte fabric folds. No glow, halos, bloom, clipped highlights, harsh shadows, or retouched plastic skin. Do not add any text, panel labels, or logos.
```

---

## Example 3: Generating a 3-Panel Sheet from Text Only (Photoreal)

**User request:** Create a photoreal 3-panel character sheet for a tall athletic Black woman with braided hair wearing minimalist charcoal streetwear.

**Character Sheet Build — set 16:9 horizontal**
No references — text-only build.

```text
Create a photorealistic three-panel character sheet composed as one horizontal frame divided into three equal vertical panels by thin white lines on a uniform medium neutral-gray studio background with soft, even lighting. Place a tight close-up front portrait on the left (head to upper chest), a dead-on full-body front view in the center, and a dead-on full-body back view on the right. In the center front body view, cover the head with a solid flat neutral-gray circle matching the background so the left portrait is the sole visible front face.

The subject is a tall, athletic Black woman with warm deep-brown natural matte skin, strong defined cheekbones, almond dark-brown eyes, full natural brows, a calm closed-mouth expression, and waist-length neat box braids parted down the center. In both full-body panels, she stands dead-on with shoulders and hips square, arms relaxed at her sides, feet parallel, and weight even. She wears the same outfit in every visible view, including the neckline in the portrait: an oversized heavyweight charcoal cotton hoodie worn down (hood resting flat on the back), relaxed matching charcoal fleece joggers with cuffed ankles, and clean off-white low-top leather sneakers.

Maintain identical skin tone across all three panels, realistic fine skin texture, crisp braid detail, and natural matte fabric drape. No glow, halos, bloom, harsh directional shadows, skin retouching, or waxy sheen. Do not add any text, numbers, labels, or logos.
```

---

## Example 4: Animated 3-Panel Sheet (Style Lock Applied)

**User request:** Build a stylized 3D feature-animation 3-panel character sheet of an inventor boy in a cobalt work apron.

**Character Sheet Build — set 16:9 horizontal**
No references — text-only build.

```text
Create a stylized 3D animated three-panel character model sheet composed as one horizontal frame divided into three equal vertical panels by thin white lines on a flat medium neutral-gray background with even model-sheet lighting. Place a close-up front portrait on the left (head to collar), a dead-on full-body front view in the center, and a dead-on full-body back view on the right. In the center front body view, cover the head with a solid flat neutral-gray circle matching the background so only the left portrait shows the front face.

Appealing pushed feature-animation proportions with slightly larger expressive eyes, simplified clean nose and mouth construction, smooth matte subsurface-toned skin without pores, sculpted hair shapes with select separated strands, rich controlled color, and tactile cloth weight applied identically across all three panels. The character is a lean boy with tousled auburn hair, bright hazel eyes, light freckles across the nose bridge, and a slight friendly closed-mouth smirk. He stands dead-on in both body views with arms relaxed and feet planted evenly, wearing a rolled-sleeve cream linen shirt, a heavy cobalt-blue canvas work apron with brass buckles and a front tool pocket, cuffed dark khaki trousers, and chunky brown laced work boots—consistent across every panel, including the shirt collar and apron straps in the portrait.

Keep flat uniform background gray, consistent palette values across all panels, and clean crisp silhouettes. No dramatic rim light, cast floor shadows, bloom, halos, depth-of-field blur, text, labels, or logos.
```

---

## Concise vs. Bloated Prompt Comparison

| Anti-Pattern (Bloated) | Best Practice (Concise) |
| :--- | :--- |
| 150-word negative list (`no seam line, no gradient, no hotspot, no vignette, no falloff, no key-and-fill, no cheek triangle, no nose shadow, no kicker, no rim light, no ambient occlusion...`) | `"flat medium neutral-gray studio background with soft, even lighting. No glow, halos, bloom, clipped highlights, or harsh shadows."` |
| 180-word severed-neck / ghost-mannequin negation block (`no stump, no blood, no skin, no anatomy, not blurred, not faded, not dissolving, no wisps, no smoke...`) | `"cover the head with a solid flat neutral-gray circle matching the background so the left portrait is the only visible front face."` |
| Repeating orientation lock text verbatim 3–4 times per prompt | State dead-on square stance once for both body panels, overriding any angled reference pose. |
| Writing `16:9` or `3:4` inside the image prompt | Put the aspect ratio in the delivery header (`set 16:9 horizontal`) and describe framing in prose. |
