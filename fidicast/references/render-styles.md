# Render Styles: Photoreal & Animated Locks

## Contents
- [Photoreal Studio Neutrality](#photoreal-studio-neutrality)
- [Photoreal Fidelity & Flattering Ceiling](#photoreal-fidelity--flattering-ceiling)
- [Animated Style Locks](#animated-style-locks)
- [Photoreal-to-Animated Translation](#photoreal-to-animated-translation)

---

## Photoreal Studio Neutrality

A character sheet is a downstream anchor, not a cinematic scene frame. Harsh directional lighting, warm color casts, or dramatic shadows bake into the character and fight future scene lighting.

**Standard photoreal lighting & backdrop phrasing (concise):**
- **New sheet / plate:** `Uniform medium neutral-gray studio background with soft, even, neutral studio lighting—no harsh directional shadows, rim light, background gradient, vignette, or color cast. Skin and garments render at their true natural colors without cooling or washing out against the gray.`
- **Editing an existing sheet:** `Preserve the gray background, framing, and soft lighting.`
- **Pure white backdrop (only if user explicitly requests white):** Swap `medium neutral-gray` to `flat pure white`, keeping soft even lighting and explicit anti-halo/anti-bloom blockers.

**Why medium neutral gray beats white or black:** Pure white and pure black maximize edge contrast, triggering halos, bloom, and hair-edge instability when downstream image or video models extract the character.

---

## Photoreal Fidelity & Flattering Ceiling

Realism should look authentic and natural without looking clinical, harsh, or plastic:

- **Skin:** Natural fine pores, subtle peach fuzz, realistic shading, unretouched matte-to-natural finish (not waxy, airbrushed, or overly glossy). Avoid unrequested blemishes or harsh clinical artifacts.
- **Hair:** Individual strands and natural flyaways appropriate to the texture.
- **Teeth (when smiling):** Preserve natural white tooth shade with individual tooth definition and subtle realistic shading—never neon-white, glowing, or artificially bleached.
- **Fabrics:** Authentic weave, matte/sheen finish, drape, stitching, buttons, piping, and hems.
- **Concise photoreal guardrail line:**
  > `No glow, halos, bloom, clipped highlights, or artificial bleaching. Do not retouch the skin, alter the expression, redesign the face, or add any text or logos.`
- **Smooth/doll-coded photoreal (explicit request only):** Specify `smooth natural matte skin without visible pores, still organic and never waxy or plastic.`

---

## Animated Style Locks

Animated characters require a **verbatim style lock**—a concise 2–3 sentence visual description approved once by the user and repeated verbatim across every prompt and sheet for that character so proportions and shading never drift.

Let the user describe their look first. If they have no preference, offer one of these three starting points (describe by visual craft, never by studio or IP name):

### 1. Graphic Realism (Default Animated)
> `Realistic human proportions and bone structure rendered with simplified matte poreless skin, broad soft value shifts for form, crisp compressed specular highlights on glossy surfaces, detailed weighted cloth folds, fine drawn contour accents on edges and stray hairs, lifted tinted blacks, and controlled saturated accents.`

### 2. Stylized 3D Feature
> `Appealing pushed 3D feature-animation proportions with slightly larger expressive eyes, clean simplified nose and mouth construction, smooth matte subsurface-toned skin without pores, sculpted hair forms with select separated strands, rich controlled colors, and tactile garment weight.`

### 3. 2D Hand-Drawn
> `Clean confident 2D linework with variable stroke weight, flat color fills with single-tone cel shading, graphic shape language for hair, designed expressive eyes, and garments defined by clean fold lines.`

**Animated sheet enforcement:** Always state that the style lock applies identically across all panels (portrait, front body, and back body), and omit photoreal micro-detail (pores, peach fuzz, iris fibers) that contradicts the style.

---

## Photoreal-to-Animated Translation

When converting an existing photoreal character or sheet into an animated character:

1. Attach the photoreal plate as the reference.
2. Explicitly separate **what stays identical** from **what changes**:
   - Keep face structure, proportions, hair color/cut, skin tone, outfit construction, and every identity marker identical.
   - Change only the rendering medium to the approved verbatim style lock across all visible views.
3. Preserve the same single-face 3-panel layout (left close-up portrait, center dead-on front body with neutral-gray head-cover circle, right dead-on back body) on flat neutral gray.
