# Aperture & Optics Reference for Anamorphic Lenses

## Contents
- [Why Anamorphic Aperture Behaves Differently](#why-anamorphic-aperture-behaves-differently)
- [Choosing the Aperture Tier](#choosing-the-aperture-tier)
- [Practical Wide-Open Considerations](#practical-wide-open-considerations)
- [Scene-to-Aperture Pairing Matrix](#scene-to-aperture-pairing-matrix)

---

## Why Anamorphic Aperture Behaves Differently

Aperture numbers (`f/1.4`, `T2.0`, `f/5.6`) control both light transmission and depth of field. On anamorphic glass, aperture interacts with horizontal optical squeeze and produces two distinct traits compared to spherical lenses:

- **F-stops vs. T-stops**: Still photography lenses use **f-stops** (a mathematical ratio of focal length to entrance pupil, e.g. `f/2.0`). Cinema anamorphic lenses use **T-stops** (e.g. `T2.0`, `T2.8`), which measure actual light transmission through the glass elements. T-stops guarantee consistent exposure when swapping lenses on set.
- **Squeezed depth of field & oval bokeh**: Because anamorphic elements compress the horizontal axis (commonly 1.33x, 1.5x, 1.8x, or 2x) onto the sensor and desqueeze on playback, out-of-focus background highlights stretch into **tall vertical ovals** rather than circles. The lens also exhibits shallower perceived depth of field for a given horizontal field of view than an equivalent spherical wide lens.

For AI image and video generators, raw stop numbers (`T2.0` or `f/1.4`) carry weak visual weight on their own. Always pair or replace them with the physical optical evidence listed below.

---

## Choosing the Aperture Tier

### 1. Wide Open (`f/1.2`, `f/1.4`, `f/1.8`, `T2.0`)
- **Visual signature**: Strongest vertical oval bokeh, heaviest horizontal streak flares, pronounced edge softness, dreamy halation/bloom around highlights, and a razor-thin focal plane.
- **Optical trade-off**: Focusing is demanding because anamorphic lenses focus differently along horizontal and vertical axes; corners and edges soften noticeably, especially on vintage or budget designs.
- **Prompt wording**: `wide open aperture with razor-thin depth of field, soft dreamy edges, heavy horizontal streak flare off [source], and prominent elongated vertical oval bokeh on [background lights]`

### 2. Stopped Down (`f/2.8` to `f/5.6` / `T2.8` to `T5.6`)
- **Visual signature**: Sharpens the entire frame from center to edge, resolves corner softness and spherical aberration, and keeps focus pulling reliable while retaining a subtle, unmistakable vertical oval bokeh shape and controlled flares.
- **Optical trade-off**: Less dramatic background melt than wide open, requiring closer camera-to-subject distance if strong separation is still needed.
- **Prompt wording**: `stopped down aperture for crisp edge-to-edge sharpness, controlled horizontal flare off [source], and subtle elongated vertical oval bokeh in the background`

### 3. Deep Focus (`f/8` and higher / `T8+`)
- **Visual signature**: Both foreground and distant background remain sharp, bokeh ovals recede, flares stay restrained, and rectilinear architectural geometry reads cleanly.
- **Optical trade-off**: Loses the dreamy shallow-DOF separation; relies on framing, 3/4 diagonal depth, and 2.39:1 composition to signal cinema scale.
- **Prompt wording**: `deep focus with crisp clarity from foreground [object] through distant [background], clean rectilinear anamorphic geometry, minimal bokeh, and restrained highlight bloom`

---

## Practical Wide-Open Considerations

Use these rules both when advising users on real-world camera setups and when keeping AI prompts physically plausible:

### ND Filters & Shutter Speed Outdoors
Shooting wide open (`f/1.4`–`T2.0`) in daylight floods the sensor. To keep cinematic 180° motion blur—shutter speed at **1/48s or 1/50s for 24fps**—cinematographers add a **Neutral Density (ND) filter** (fixed or variable) in front of the lens.
- **Real-world advice**: Recommend ND 0.9 to ND 1.8 (3–6 stops) for overcast-to-bright sun at `T2.0`, keeping shutter locked at 1/48s.
- **Prompt translation**: Describe controlled highlights, rich sky detail, and natural cinema motion blur rather than blown-out daylight or frozen high-shutter-speed action.

### Minimum Focus Distance & Diopters
Many anamorphic lenses cannot focus closer than **2 to 3 feet (0.6–0.9 m)** when wide open. Getting tight close-ups or inserts requires adding a **diopter** (close-up lens filter, e.g. `+1`, `+2`, or split-field diopter) to the front of the lens.
- **Real-world advice**: Recommend a `+1` or `+2` achromatic diopter for wide-open close-ups, or stepping back with an 85 mm focal length.
- **Prompt translation**: For tight foreground inserts on wide anamorphic glass, write `close-up diopter optics with razor-thin close focus on [object] and dreamy edge falloff` so the blur feels optically authentic.

### Focus Breathing & Squeeze-Factor Shift ("Mumps")
Some budget or front-anamorphic lenses shift their effective squeeze factor slightly when racking focus at wide apertures, making faces appear subtly wider or narrower as focus moves—classic anamorphic "mumps."
- **Real-world advice**: Test focus pulls on faces wide open before shooting; stop down to `T2.8–T4` or step back to minimize squeeze shift.
- **Prompt translation (video)**: Explicitly write `locked squeeze ratio, minimal focus breathing` for clean modern cinema pulls, or lean into `subtle vintage anamorphic focus breathing` only if retro texture is intended.

---

## Scene-to-Aperture Pairing Matrix

When a user specifies their lens and scene (or asks for an aperture/filter setup), use this matrix to give a direct recommendation:

| Scene Type | Recommended Aperture | Practical Filter / Gear Note | Prompt Emphasis |
| :--- | :--- | :--- | :--- |
| **Bright daylight exterior (establishing)** | `T8–T11` (`f/8–f/11`) | Light ND if needed for 1/48s at 24fps | Deep focus, daylight 250-speed stock, rectilinear geometry |
| **Bright daylight exterior (shallow portrait)** | `T2.0–T2.8` (`f/2.0–f/2.8`) | Heavy ND (ND 1.2–1.8) to keep 1/48s shutter | 85 mm, ND-balanced highlights, vertical oval foliage/sky bokeh |
| **Overcast / golden hour narrative** | `T2.8–T4.0` (`f/2.8–f/4.0`) | Moderate ND (ND 0.6–0.9) | Sharp frame, subtle oval bokeh, warm-orange backlit flare |
| **Low-light night / neon street** | `T1.4–T2.0` (`f/1.4–f/2.0`) | No ND; watch 2–3 ft minimum focus | Strong vertical oval bokeh on wet reflections, horizontal blue/cyan or warm streak |
| **Close-up portrait / tight insert** | `T2.8–T4.0` (or `T2.0` + diopter) | `+1`/`+2` diopter if closer than 2–3 ft | 85 mm (or diopter look), crisp eyes, soft background melt |
| **Fast-moving action / rack-focus video** | `T2.8–T5.6` (`f/2.8–f/5.6`) | Easier focus pulling; reduces squeeze breathing | FOV in degrees, locked lens, minimal focus breathing |
