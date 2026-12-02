# Sheet Layouts, Orientation, and Head Occlusion

## Contents
- [Standard 3-Panel Layout Rules](#standard-3-panel-layout-rules)
- [Dead-On Orthographic Alignment](#dead-on-orthographic-alignment)
- [Head Occlusion: Gray Circle (Default) vs. Headless Cut](#head-occlusion-gray-circle-default-vs-headless-cut)
- [6-Panel Grid (Explicit Request Only)](#6-panel-grid-explicit-request-only)
- [Reference Tag Syntax Across Tools](#reference-tag-syntax-across-tools)

---

## Standard 3-Panel Layout Rules

Use a single horizontal frame (`16:9` in tool settings) split into **three equal vertical panels** separated by thin clean white vertical lines:

1. **Left — Close-up portrait**: Head to upper chest/collar, face filling the panel cleanly (never waist-up). This panel carries maximum pixel density for facial identity, eyes, hair texture, and expression. Always include the upper garment neckline/collar so the portrait visually ties to the outfit.
2. **Center — Full-body front view (head occluded)**: Complete figure from headroom down to full footwear or bare feet. Arms relaxed slightly away from the torso, hands natural, feet parallel. Head covered by a solid flat neutral-gray circle matching the background.
3. **Right — Full-body back view (head attached)**: Complete rear view from crown to heels. Shows hair length/fall from behind, collar/hood/back seams, hems, and footwear heels.

**Why 3 panels is the default:** A single image has a fixed pixel budget. Three tall vertical panels preserve crisp facial resolution in the portrait and clear garment seams in the body views. Never offer 6-panel layouts unless the user asks.

---

## Dead-On Orthographic Alignment

A character sheet functions as an identity and wardrobe reference, so every panel must be strictly orthographic unless the user explicitly asks for an angled view:

- **Front body (Center)**: Shoulders and hips square and level to camera, both sides equally visible, weight even across both feet, feet pointing straight forward.
- **Back body (Right)**: Directly from behind, spine centered, shoulders and hips square and level, no glance back over the shoulder.
- **Portrait (Left)**: Head level and squared to camera, both ears balanced, eyes into camera.

**Overriding angled references:** Source outfit photos frequently have a 15–30° hip-cocked stance. Explicitly instruct the model to square the stance:
> `Stand the figure dead-on in both body views with shoulders and hips square and even weight on both feet, overriding any angled pose in the reference.`

When **editing an existing character sheet** whose poses are already correct, lock the existing poses instead:
> `Preserve his body proportions, poses, and bare feet.`

---

## Head Occlusion: Gray Circle (Default) vs. Headless Cut

Only **one front face** should appear on the sheet (the left close-up portrait). Two visible front faces cause downstream image and video models to blend the low-resolution body face with the portrait, softening identity.

### Default: Solid Neutral-Gray Circle
- **How to prompt:** `Cover the head in the center front body view with a solid flat neutral-gray circle matching the background, keeping the neck and collar natural below it.`
- **When editing an existing sheet with the circle:** `Preserve the gray circle covering the head in the center view.`
- **Why it is default:** Clean, natural, reliable across all image models, preserves true vertical proportions and headroom, and completely eliminates gore/stump/hollow-neck generation artifacts.

### Escape Hatch: Headless Cut (Only If Explicitly Requested)
Use only when a user specifically asks for a headless mannequin look instead of a gray circle. Pick the variant by neckline:

- **Ghost mannequin (closed/high necklines: crew, turtleneck, collared shirt, jacket, hoodie)**: State `no head, no neck, and no hair; the [specific collar name] holds its 3D worn shape as an empty dark hollow with full headroom above the shoulders, no skin or anatomy visible.`
- **Clean neck cut (open/strapless necklines: camisole, V-neck, halter, wide scoop)**: State `no head and no hair; the neck ends cleanly in a flat horizontal dress-form edge at the base of the throat with full headroom above it, no blur or anatomy detail.`

---

## 6-Panel Grid (Explicit Request Only)

If the user explicitly requests a 6-panel turnaround sheet, note once that six cells reduce facial pixel resolution compared to the 3-panel default, then proceed cleanly.

- **Layout:** `3×2` horizontal grid with thin white dividers, no rendered text or labels.
- **Default cells:**
  - Top row: Full-body front (dead-on, gray circle over head if single-face lock is desired) · Left 90° profile close-up · Full-body back (dead-on).
  - Bottom row: Right 90° profile close-up · Front close-up portrait (dead-on) · One detail close-up (jewelry, tattoo, footwear, or prop—confirm with user).
- **Profiles:** Specify direction (`facing screen-left` / `facing screen-right`) as true 90° profiles so ear, jawline, and nose silhouette read cleanly.

---

## Reference Tag Syntax Across Tools

Match the reference syntax to whatever platform the user is running:

| Platform / User Cue | Reference Syntax |
| :--- | :--- |
| User uses `<<<image_1>>>` (e.g., Kling / Omni-style editors) | Preserve exact tags (`<<<image_1>>>`, `<<<image_2>>>`). |
| User uses `@image1` or `@img1` | Preserve exact `@` handle syntax. |
| General / unspecified image model | Use clean prose: `"the attached character reference"`, `"the first reference"`, `"the second reference"`. |

When attaching two or more references, always assign explicit roles in the first paragraph so the model does not average them (e.g., `"Take facial identity, hair, and skin tone from the first reference; take the jacket construction and color from the second reference."`).
