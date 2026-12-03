# Camera and Light

## Contents
- [Shot size](#shot-size)
- [Focal length and FOV](#focal-length-and-fov)
- [Camera placement and movement](#camera-placement-and-movement)
- [Optical techniques](#optical-techniques)
- [Extreme-FOV multishot consistency stack](#extreme-fov-multishot-consistency-stack)
- [Light, color and atmosphere](#light-color-and-atmosphere)
- [Physics language](#physics-language)

---

## Shot size

| Abbr | Meaning | In frame |
| :--- | :--- | :--- |
| ECU | Extreme close-up | a detail: eyes, button, headlight, hand |
| CU | Close-up | full face / one element large |
| MCU | Medium close-up | head and shoulders |
| MS | Medium shot | roughly to the waist |
| WS | Wide shot | full figure + surroundings |
| EWS | Extreme wide | scale, location |

Two levers define how a shot looks: **shot size** and **focal length**.

## Focal length and FOV

Scope: this is the generic step set. Cinema-scope optical evidence (aperture tiers, vertical oval bokeh, horizontal streak flares, focus anchoring, diopters/ND, film stock grain, 2.39:1) belongs to `anamorphic`, and its values win when it is active.

Think in mm while planning, write **FOV in degrees** in the prompt. Degrees describe the field of view directly and leave less room for a generator to guess a sensor size. For a generator that responds better to plain words, write the equivalent ("wide-angle", "portrait-lens compression") alongside or instead.

| Lens (planning) | Effect | Use for |
| :--- | :--- | :--- |
| 24–35mm | space, slight perspective distortion | action, immersion, wides |
| 50mm | natural perspective | realism, neutral shots |
| 85mm | soft bokeh, subject separation | portrait, emotion |
| 135mm+ | strong compression, watching from afar | observation, distance, sport |

| FOV | mm equiv | Purpose | When |
| :--- | :--- | :--- | :--- |
| 180° | fisheye | spherical distortion | POV, dream-state |
| 107° | 14–16mm | architectural ultra-wide | huge interiors, epic establish |
| 84° | 20–24mm | wide | establish, group blocking |
| 63° | 28–35mm | observational | wide observation, reportage |
| 47° | 40–50mm | neutral human perspective | universal establish, medium |
| 29° | 75–85mm | portrait compression | medium-isolate, dialogue bust |
| 18° | 100–135mm | natural portrait | close portrait, identity-preserving |
| 12° | 180–200mm | tele-detail | hands, objects, detail-on-wide |
| 8° | 300–400mm | extreme compression | observation, broadcast |

- Use discrete steps, not `"23°"`: pick the nearest (`18°` or `29°`). Discrete steps keep generators and multishots from drifting between nearly equal values. `anamorphic`'s explicit FOV (e.g., `57°` for 40 mm) is accepted.
- Multishot: set FOV **per segment** and add `no drift mid-segment`.
- Faces: keep off ultra-wide steps (stretched proportions).

## Camera placement and movement

- State height, distance, and the **operator axis** in `SHOT n:`; place the camera on the shadow side of the subject when light is directional. If `anamorphic` already supplies a static camera anchor, start from that anchor and add movement here.
- **One camera instruction per shot.** Stacked moves produce jitter or a muddled blend; sequence them across stages instead.
- **Motivate every move**: the camera pushes because the character realizes, tracks because the car moves, lags half a beat because the operator is human.
- Say what the camera **is**: handheld with 1–2 cm tremor, locked-off tripod, gimbal glide, phone on a rock that wobbles then locks, drone catching lens droplets.
- State camera motion and subject motion separately so the generator does not fuse them.
- Speeds in km/h: `"camera pans at 5 km/h"`.

## Optical techniques

**Observation pattern (hidden-camera effect)**: all three ingredients together.
1. Foreground occlusion: out-of-focus obstruction over 20–30% of the frame (wall, pillar, branch, arch).
2. Atmospheric haze between camera and subject.
3. Distance vantage: super-tele `8°–12°`, operator anchored far away.
Change the occlusion type between beats; keep the vantage single.

**Sports broadcast:** `8° super-tele + handheld 1–2 cm tremor + "anchored at distance, finding the action"`.

**Detail-on-wide (snake cam):** `84° wide FOV + low-angle right against a small object`: foreground object exaggerated, background recedes.

**Intimate wide:** `63–84° FOV on a close face`: face centered, surroundings readable without blur.

**Tele compressed air column** at `8°–12°`: `"dust suspended in the long compressed air column between camera and subject"`, `"heat shimmer compressed into a wall of haze in front of the figure"`.

## Extreme-FOV multishot consistency stack

For extreme FOV (`8°`, `107°`) multishots, use all four mechanisms; with fewer, they tend to break down after 2–3 beats:
1. **Sequence-wide identity lock**: one location reference across all beats.
2. **LENS LOCK opener**: explicit FOV phrase at the start of each beat.
3. **LENS CHECK closer**: confirm the FOV at the end of the beat.
4. **Color via material + light**, not as a list.

## Light, color and atmosphere

- **Light belongs in `VISUAL LOOK:`** (with shot-specific light/shadow interactions inside `SHOT n:`). State source, direction, exposure, and key/fill relationship for this scene; keep one source's rhythm across cuts.
- **Skin & film grain discipline in `VISUAL LOOK:`**: Keep film grain subtle and confined to shadows/midtones (`fine shadow grain`)—never copy `fidicast`'s still-sheet `"unretouched skin texture"` phrasing into `VISUAL LOOK:`. Paired with grain and directional Kelvin contrast, `"unretouched skin texture"` over-etches pores and creases, aging characters beyond their reference; use `"clean natural skin"` or `"smooth healthy skin"` in `CHARACTERS:` (reserving weathered texture strictly for deliberately older characters), and keep close-up fill soft at eye level when dusk or night lighting runs contrasty.
- **White balance in Kelvin**, set to the mood and fixed within a scene: `3200K` (tungsten warmth), `4000K` (mixed), `5600K` (daylight), `8500K` (cold shade).
- **Color = material + light beam + compositional role** in `VISUAL LOOK:` (and material references in `ENVIRONMENT:` / `CHARACTERS:`):
  - ❌ "the woman wears red, the man wears blue"
  - ✅ "crimson silk scarf catching the cold tungsten spill from the corridor"
- **Atmosphere as numbers** in `ENVIRONMENT:`: `fog density 40%, haze visible at 15 meters`; rise in steps across shots (`20% → 40% → 60%`).
- **Background in layers** in `ENVIRONMENT:`: foreground / midground / background, each stated.

## Physics language

- Physical action interaction (dust kicking up, rain dripping, heavy tray sagging forearms) lives inside `SHOT n:`; persistent mass, inertia, contact shadow, and anti-impact guardrails live in `LOCKS:`.
- **Cracks and breaks without an impact point (anti-impact lock):** `"crowd PRESSES, not strikes"`; `"fracture originates from edge stress, not center impact"`; `"no impact point, pressure-based crack"`; sequence timing edge-to-center, not radial from a point.
- **Mechanisms**: spell out the movement (`"flips the hinged cap open with his thumb, the cap stays attached"`), not `"opens the tube"`.
- **Mixed time-speed** (real-time + slow-mo): hard cuts only between speed modes; each `SHOT n:` is one speed start to finish.
