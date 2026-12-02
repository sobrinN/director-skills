# Upstream Character Building Stations

Use these workflows when the user does not yet have a locked character or approved outfit image ready for a 3-panel character sheet.

## Contents
- [Pipeline Order](#pipeline-order)
- [Station A: Face Lock (New Character)](#station-a-face-lock-new-character)
- [Station B: Permanent Additions & Expression Sets](#station-b-permanent-additions--expression-sets)
- [Station C: Single-Image Outfit Build](#station-c-single-image-outfit-build)
- [Station D: Outfit Replacement (Two-Reference Swap)](#station-d-outfit-replacement-two-reference-swap)

---

## Pipeline Order

| Station | When to use | Prerequisite |
| :--- | :--- | :--- |
| **A — Face Lock** | Inventing a brand-new character from scratch | Locked text spec |
| **B — Additions** | Changing permanent traits (hair, scars, piercings) or making expression sheets | Approved face lock |
| **C — Outfit Build** | Putting a full outfit onto a locked character as one full-body reference | Approved face lock |
| **D — Outfit Replacement** | Swapping a locked character into an outfit & pose from another photo | Character ref + outfit ref |
| **Character Sheet** | Generating or editing the 3-panel turnaround sheet (see `SKILL.md`) | Approved character/outfit ref (or full text spec) |

---

## Station A: Face Lock (New Character)

### Step 1 — Lock the Text Spec First
Fixing facial identity in text is instant; fixing it across ten generations is costly. Mirror back a compact spec and wait for approval:
- **Apparent register**: Build and bearing (avoid raw age numbers if unnecessary; describe maturity visually).
- **Face**: Head shape, jaw, cheekbones, brows, eye shape/color, nose, lips.
- **Skin**: Tone, undertone, and natural finish.
- **Hair**: Color nuance, length, texture, part, styling.
- **Identity markers**: Piercings, scars, freckles, tattoos—each anchored to an anatomical landmark.
- **Style lock** (animated only).

### Step 2 — Write the Canonical Face Lock Prompt
Set **3:4 vertical** in the tool. Frame forehead to upper chest with the face filling most of the frame. Use a neutral baseline top (plain black thin-strap camisole or plain black ribbed tank, no jewelry or logos) so nothing distracts from identity.

```text
A clean character reference close-up headshot of [heritage/build visual handle], framed vertically from the forehead to the upper chest with the face filling most of the frame.

[Detailed face structure, eyes, brows, nose, lips, skin tone and finish, hair color/length/texture/part, default makeup if any, and exact identity markers anchored to facial landmarks.]

Wearing a plain [black thin-strap camisole / black ribbed tank] with no jewelry, logos, or graphics. Head level and squared dead-on to camera, neutral relaxed expression, eyes directly into the lens, lips closed and relaxed.

Uniform medium neutral-gray studio background with soft, even studio lighting and natural matte skin texture. No glow, halos, bloom, harsh shadows, skin retouching, text, or logos.
```
*(For animated characters, replace the final paragraph with the approved verbatim style lock + flat neutral-gray backdrop.)*

---

## Station B: Permanent Additions & Expression Sets

| Change | Re-lock Face Plate? |
| :--- | :--- |
| Hair color, length, or cut | Yes |
| Facial piercing, facial scar, permanent makeup | Yes |
| Body tattoo or hidden ear piercing | No — record in spec and include in body/sheet prompts |
| Expression sheet | No — generate a 3-panel expression sheet |
| Major aging shift | Rebuild from Station A |

Version locks clearly (`lock-01`, `lock-02-short-hair`) so states never blur.

### Identity Firewall (Mandatory for Re-Locks)
Include this concise firewall verbatim, naming only the target change:
> `Keep everything about the character identical to the attached reference except [specific change]: preserve the exact head shape, bone structure, eyes, brows, nose, lips, skin tone, texture, and all existing markers. Change only [specific change].`

### Expression Set (3-Panel Headshot Sheet)
Generate one horizontal `16:9` 3-panel headshot sheet (neutral · signature expression · intense/extreme expression) with identical framing, neutral gray background, soft lighting, and wardrobe. Describe **facial mechanics**, not just emotion labels (e.g., `"inner brows drawn together and slightly lowered, eyes narrowed, lips pressed firm, jaw set"`).

---

## Station C: Single-Image Outfit Build

1. **Text proposal first**: List garments top-to-bottom (fabric, finish, color, cut, collar, sleeves, hems, closures, footwear, jewelry/accessories) and confirm open decisions before writing the prompt.
2. **Build directly on the locked character** (set `2:3` or `9:16` tall vertical in tool):

```text
A full-body character reference of the same [woman / man] from the attached character reference, framed head to toe with footwear fully visible on a uniform medium neutral-gray studio background with soft, even lighting.

[If attaching garment references: state explicitly what each reference governs.]

[Complete outfit top-to-bottom: focus on layering, fit on this body, material overrides, and anything cropped out of references.]

Standing [pose — e.g., dead-on or slight relaxed stance], chin level, eyes to camera, [expression]. Preserve natural facial identity, skin texture, and authentic fabric folds. No glow, halos, bloom, harsh shadows, skin retouching, text, or logos.
```

**Material override rule:** If a garment reference has the right cut in the wrong color/fabric, state it directly: `"Use the jacket reference for cut and seam construction only; render it in matte olive cotton instead of leather."`

---

## Station D: Outfit Replacement (Two-Reference Swap)

Always assign explicit reference roles so the model never averages faces or garments:
- **Reference 1** = Outfit and pose source.
- **Reference 2** = Character identity source.

```text
Replace the person in the first reference with the character from the second reference. Keep the outfit, colors, fabrics, fit, footwear, accessories, body pose, and hand placement from the first reference exactly. Match the face, bone structure, body proportions, skin tone, hair, and every identity marker from the second reference exactly. Full-body framing on a uniform medium neutral-gray studio background with soft, even lighting.

Preserve natural skin texture and realistic fabric drape. No glow, halos, bloom, harsh shadows, skin retouching, text, or logos.
```
*(For animated characters, add: `"Render the entire result in the character's animated style, translating the outfit's construction cleanly into that style."`)*
