# Style, Panel Framing, Lighting, and Sheet Anchoring

## Contents
- [Extracting Anchors from the Character Reference](#extracting-anchors-from-the-character-reference)
- [Layout Lock](#layout-lock)
- [Medium-Faithful Style Locks](#medium-faithful-style-locks)
- [Panel Framing and Camera](#panel-framing-and-camera)
- [Lighting](#lighting)
- [Physics and Clean-Frame Guardrails](#physics-and-clean-frame-guardrails)

---

## Extracting Anchors from the Character Reference

Distill a compact **identity paragraph** (2-4 sentences, written once) from the image sheet, other image, or description. Capture what drifts first:

1. **Medium and rendering style:** live-action, 2D anime cel-shaded, 3D stylized, painterly, comic ink, stop-motion.
2. **Face and hair landmarks:** apparent age, skin tone, eye color/shape, brows, lips, hairstyle/length/parting, facial hair, scars, freckles, glasses.
3. **Wardrobe (one clause per garment):** cut, material, color, layers, collar, fasteners, jewelry. The video sheet shows the full body, so include footwear and the rear of the outfit.
4. **Props** only if the performance uses them, sized against the body.

If the image is a fidicast-format sheet, do not re-describe what it already carries beyond these anchors. If only text was given, invent the minimum concrete look and flag it in the delivery header.

---

## Layout Lock

The video must reproduce the fidicast sheet layout, and the layout must hold for the whole clip. State once, near the top:

> *"A [N]-second video character sheet in one continuous locked-off shot: a horizontal three-panel layout with thin white dividers on a seamless neutral gray backdrop, soft even studio lighting. Left panel: extreme close-up of the face, the only visible front face. Center panel: full body front view with the head covered by a solid gray circle that matches the backdrop and follows the head. Right panel: full body back view. Panels stay fixed in size and position; nothing crosses a divider; no cuts, no camera movement."*

Rules: the face panel is the most prominent (extreme close-up filling it); the circle is flat, same gray as the backdrop, and moves with the head so no face ever shows in the center panel; the back view keeps the head; all three panels share one timeline.

---

## Medium-Faithful Style Locks

Match the technical, texture and motion vocabulary to the character's medium. Never paste live-action film jargon onto a 2D character, or anime cel-shading onto a photoreal actor.

### 1. Photorealistic Live-Action
- **Visual lock:** Natural cinematic live-action footage, tactile real-world materials (matte fabrics, visible weave, natural skin pores, fine vellus hair, subtle facial asymmetry, zero plastic sheen or AI airbrushing).
- **Motion cadence:** Real-time 24fps cinematic cadence with natural 180-degree shutter motion blur; smooth frame-to-frame continuity with no interpolation shimmer or uncanny smoothness.
- **Avoid:** Calling it "8K hyper-detailed Unreal Engine" (triggers glossy CGI artifacts).

### 2. 2D Anime / Cel-Shaded Illustration
- **Visual lock:** High-craft theatrical 2D hand-drawn animation matching the sheet's exact line weight, color palette, cel-shadow shapes, and eye highlight design. Crisp inked outlines, clean two-tone or soft-gradient shading, expressive anime mouth shapes synced cleanly to syllables.
- **Motion cadence:** Fluid theatrical anime animation (animated on twos for crisp pose-to-pose clarity, shifting to ones on fast reactions), lively hair-lock secondary motion, clean line stability with no line boil or accidental 3D extrusion.
- **Avoid:** Photorealistic skin pores, camera shutter-angle jargon, or "photorealism" keywords.

### 3. 3D Stylized / Animated Feature
- **Visual lock:** Feature-quality stylized 3D animation matching the sheet's proportions, shader softness, subsurface skin warmth, stylized hair clumps, and tactile cloth micro-weave—preserving the sheet's stylized silhouette rather than pushing toward realism.
- **Motion cadence:** Smooth 24fps theatrical animation with appealing anticipation, subtle squash-and-stretch in facial cheeks/brows, and clean weight follow-through.
- **Avoid:** Live-action film grain or "not a 3D render" phrasing that contradicts the sheet.

### 4. Painterly / Illustrated / Comic
- **Visual lock:** Preserve the sheet's visible brushwork, gouache/watercolor paper grain, or comic halftone/ink hatching consistently across motion so textures travel cohesively with the character rather than swimming like a static filter.
- **Motion cadence:** Deliberate illustrated frame cadence with expressive poses and clean silhouette readability.

---

## Panel Framing and Camera

The camera is **locked off**: this is a reference sheet, not a scene. No push-ins, handheld sway, whip pans, or zooms; nothing that changes panel framing.

| Panel | Framing | Notes |
| :--- | :--- | :--- |
| **Left, extreme close-up** | Forehead to chin fills the panel; eyes and mouth clearly readable; collar at most a sliver | Long-portrait look, soft gray falloff; head turns within about 15 degrees of front so likeness and mouth stay readable |
| **Center, full body front** | Head-to-toe, dead-on front, feet visible, small even margin of gray | Gray circle over the head; arms and hands remain visible during gestures |
| **Right, full body back** | Head-to-toe, dead-on rear, same scale as the center panel | Head attached; back of hair and rear garment details readable |

Keep the center and right panels the same scale and height so the two body views read as the same moment seen from two sides.

---

## Lighting

Neutral studio gray backdrop, soft diffused frontal-top key, even fill, no harsh cast shadows, no colored gels. This keeps identity clean and the reference reusable for later relighting. A subtle rim light is allowed only to separate dark hair or clothing from the gray.

---

## Physics and Clean-Frame Guardrails

1. **Weight and gravity:** posture is planted; hair, collars, jewelry and cloth respond to real inertia; no floating, no sliding torsos, no mannequin freezes. The back view must show the same cloth and hair response as the front.
2. **Clean frame (mandatory when there is dialogue):** one crisp sentence, e.g. *"Clean frame from first frame to last: no on-screen text, no labels, no captions, no subtitles, no watermarks, no logos, and no UI overlays."* Do not list synonyms.
3. **No extra figures:** exactly one instance of the character per panel, no mirrored duplicates, no extra people.
