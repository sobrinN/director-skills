---
name: anamorphic
description: Writes anamorphic lens blocks and cinematic still-image prompts, and advises on anamorphic optics (focal length, T-stop tiers, vertical oval bokeh, horizontal streak flares, focus anchoring, diopters, ND filters, film stock, and 2.39:1 framing). Use standalone for anamorphic still-image prompts (2.39:1 cinema stills, location plates, portraits), lens/optics advice, or standalone lens snippets. For full AI video prompts with an anamorphic or cinematic film look, shotwriter is the entry point and pulls optical evidence from this skill.
---

# Anamorphic Look

Produce genuine anamorphic imagery by writing the **visual evidence** of the lens rather than relying on the word "anamorphic." Generators ignore lens labels and bare f-stop numbers—they respond to concrete optical behavior: focal geometry, aperture falloff, vertical oval bokeh, directional streak flares, and film grain.

**Standalone vs. with `shotwriter`**:
- **Run standalone** for **still-image prompts** (`Cinematic film still...` in Section 7—this is the pack's skill for non-character-sheet cinematic image prompts), anamorphic cinematography/T-stop advice, or standalone lens snippets to paste into an existing prompt.
- **For full video prompts**: `shotwriter` is the entry point. Load `shotwriter` as master and supply only the video-applicable optical evidence (FOV in degrees + `"lens locked for the whole shot"`, aperture falloff, vertical oval bokeh, horizontal streak flare, focus anchoring, film-stock grain) for `shotwriter`'s `OPTICS` and `STYLE` layers—drop `"Cinematic film still."`, `"Clean environment plate, no characters."`, and still-only `mm` labels.

Communicate with the user in their language; write the final prompt in English. Never include camera, lens, or film manufacturer names anywhere in the prompt—describe the optical and photochemical look instead.

---

## 1. Focal Length by Job

| Job | Focal | Diagonal FOV | Why |
| :--- | :--- | :--- | :--- |
| Location / establishing / geography | 24 mm | ~84° | Default for locations; room reads, depth stacks |
| Location with a hero object or depth layers | 35 mm | ~63° | Usable blur with less edge stretch |
| Tight interior, narrow street, vehicle | 40 mm | ~57° | Prevents 24 mm from colliding with walls |
| Medium shots / performance / full body | 50 mm | ~47° | Natural facial proportions |
| Portrait / tight inserts | 85 mm | ~29° | Clean compression; never use 24 mm on faces |

- **Faces rule**: Never shoot faces on 24 mm (it stretches facial proportions). Use 85 mm for portraits, 50 mm for full body, and 35 mm for groups.
- **Video generators**: Write FOV in degrees rather than millimetres: `84° diagonal field of view, anamorphic rectilinear character. Lens locked for the whole shot.`

---

## 2. Aperture & T-Stop Selection

Cinema anamorphic lenses use **T-stops** (measured light transmission, e.g. `T2.0`) rather than mathematical f-stops (`f/2.0`), and horizontal squeeze produces shallower perceived depth of field with tall vertical oval bokeh. Always translate the aperture choice into visible frame behavior:

| Tier | Stops | Optical Evidence to Write | Best For |
| :--- | :--- | :--- | :--- |
| **Wide open** | `f/1.2–f/2.0` / `T1.4–T2.0` | Strongest elongated vertical oval bokeh, heaviest horizontal streak flares, soft dreamy edges, razor-thin focus plane | Night exteriors, neon/practical interiors, dramatic subject isolation |
| **Stopped down** *(default for characters & motion)* | `f/2.8–f/5.6` / `T2.8–T5.6` | Sharp across the entire frame, edge softness resolved, controlled flares, subtle vertical oval bokeh | Portraits, dialogue, moving subjects, balanced foreground/background |
| **Deep focus** | `f/8+` / `T8+` | Crisp foreground-to-background sharpness, minimal bokeh, clean rectilinear geometry, restrained highlight bloom | Bright daylight exteriors, wide establishing geography |

### Wide-Open Optical Constraints
Account for physical anamorphic limits whenever shooting or prompting at `f/1.2–T2.0`:
- **Daylight exposure (ND filters)**: Shooting wide open outdoors requires an ND filter to maintain 180° shutter motion blur (`1/48s` or `1/50s` at 24fps). In prompts, specify balanced highlights and natural motion blur rather than clipped skies.
- **Close-ups (minimum focus distance)**: Most anamorphic lenses cannot focus closer than 2–3 ft wide open without a close-up **diopter**. For tight inserts, either step back/switch to 85 mm or describe `close-up diopter optics with razor-thin close focus and creamy edge falloff`.
- **Video rack focus (focus breathing)**: Budget/vintage anamorphics can shift squeeze slightly during wide-open focus pulls, subtly widening or narrowing faces. Specify `locked squeeze ratio, minimal focus breathing` unless vintage character is desired.

For full T-stop vs. f-stop mechanics, practical shooting setups, and lens-to-scene pairing advice, see [Aperture & Optics Reference](references/aperture-and-optics.md).

---

## 3. Anchor Focus & Blur in Physics

Bare phrases like "strong blur" fail on wide lenses. Anchor depth of field physically:

1. **Focus point** — one named object: `Focus locked on [the nearest white line / the chair / the edge of the first column].`
2. **Camera distance** — `camera 1–3 m from the focus point`, lens at knee, waist, or chest height.
3. **Aperture tier** — match Section 2 (`wide open with dreamy edge falloff`, `stopped down for crisp edge-to-edge detail`, or `deep focus`).
4. **Layer behavior** — name what dissolves (`foreground X melts into creamy out-of-focus, far Y dissolves into soft blur`) or, for deep focus, state that foreground through distant background stays sharp.

Without a named focus point, generators default to flat, uniform sharpness.

---

## 4. Bokeh & Streak Flares as Objects

Write the anamorphic signature as concrete objects in the scene, never as bare adjectives:

```text
anamorphic bokeh with elongated vertical oval highlights on [the wet floor / the puddles / the lamp bulbs / the window glow] and a long horizontal [blue / warm-orange] streak flare off [the brightest light source in frame]
```

- **Ovals are vertical** (stretched up-down), never round. Scale intensity to the aperture tier (strong at wide open, subtle when stopped down, minimal at deep focus).
- **Streak flares are horizontal** and must match the source color temperature: blue for cool daylight/neon/LED, `warm-orange streak flare` for tungsten or fire.
- **Motivate every flare**: No bright source in frame means no streak. Include one clear highlight (lamp, horizon band, wet reflection) to justify the flare.

---

## 5. Film Stock Paired with Light

Describe stock by color balance and speed, never by brand:

| Scene Lighting | Stock Wording |
| :--- | :--- |
| Night, interiors, dusk, tungsten | `tungsten-balanced 500-speed colour negative film grain` |
| Daylight, overcast, sun, pastel | `daylight-balanced 250-speed colour negative film, fine grain` |

---

## 6. Camera Anchor & Aspect Ratio

Anamorphic wides lose spatial coherence without a fixed physical camera position:

```text
Three-quarter angle, camera set to one side looking diagonally [across the room / into the depth], lens at [knee / waist / chest] height[, tilted slightly up].
```

- Use one camera, one side of the space, one height. The 3/4 diagonal reveals anamorphic depth stacking.
- **Aspect ratio**: Default to `2.39:1`. Write `Aspect ratio 2.39:1.` at the end for natural-language generators (and set it in the UI); for flag-based generators, use the `21:9` aspect flag.

---

## 7. Assembly Order & Tech Tail

Assemble prompts in this sequence:
1. `Cinematic film still.` + location/subject in one line + mood
2. Camera anchor (angle, side, height)
3. Scene layers, foreground → background
4. Palette (60/30/10)
5. Lighting (source, color temp, direction, contrast)
6. Focus point + aperture tier + layer falloff + bokeh/flare objects
7. Tech tail

### Tech Tail Template
Adapt the bracketed parts to match the scene:

```text
Shot on real 35mm film, [tungsten-balanced 500-speed / daylight-balanced 250-speed] colour negative film grain; anamorphic [24/35/40/50/85]mm lens [wide open with soft dreamy edges / stopped down for crisp edge-to-edge sharpness / in deep focus] with [heavy / subtle / minimal] horizontal flare and gentle highlight bloom; rule-of-thirds composition; natural true-to-life color; realistic environment physics — [dust / haze / backlit rain streaks / drifting smoke / puddle ripples]; gritty documentary film realism, indistinguishable from a real photograph, absolutely no CGI or render look. No cloned or duplicated elements. [Clean environment plate, no characters.] No text, no watermark, no logo. Aspect ratio 2.39:1.
```

- **Location plates (default)**: Keep `Clean environment plate, no characters.`
- **Character or action shots (escape hatch)**: Omit `Clean environment plate, no characters.`, switch focal length to 50/85 mm (or 35 mm for groups), and prefer stopped-down (`T2.8–T5.6`) unless dreamy wide-open isolation is explicitly requested.
- **Rain**: Only reads when backlit by a lamp or neon in visible streaks—state this explicitly.

See [Worked Prompt Examples](examples/prompt-examples.md) for complete prompts across wide-open, stopped-down, deep-focus, and video scenes.

---

## 8. Negatives & Failure Fixes

- **Natural-language generators**: Phrase removals positively (`uniform tone edge to edge` instead of `no gradient`). Only the tech tail's `No cloned… No text…` lines are accepted negative exceptions.
- **Flag-based generators**: Keep negative flags to 3–5 single words max.

| Symptom | Fix |
| :--- | :--- |
| Everything sharp | Name the focus point, place camera 1–3 m away, specify wide-open falloff |
| Mushy edges or missed focus | Switch to stopped-down (`T2.8–T5.6`) wording for sharp edge-to-edge clarity |
| Round bokeh | Write `elongated vertical oval highlights` and name the surface/lights they sit on |
| No flare | Add one bright practical/highlight in frame and tie the horizontal streak to it |
| Blue flare on a warm lamp | Change streak color to `warm-orange` to match the tungsten/fire source |
| Blown-out daylight at wide open | Describe ND-controlled highlights and natural 1/48s motion blur, or step down to `T8+` |
| Impossible tight close-up on wide glass | Add close-up diopter optics wording, or switch to 85 mm |
| Fisheye / barrel distortion | Add `rectilinear` and move from 24 mm to 35 mm |
| Stretched face | Replace 24 mm with 85 mm (portrait) or 50 mm (medium/full body) |
| Face width shifts during video rack focus | Add `locked squeeze ratio, minimal focus breathing` |
| Looks like 3D render | Keep the tech tail intact (`real 35mm film`, grain, environment physics) |
| Brand or logo appears | Remove any camera/lens/film brand name and describe the visual look instead |

---

## 9. Pre-Output Verification

Before returning a prompt, verify:
- [ ] Zero camera, lens, or film brand names appear in the prompt
- [ ] Focal length (or video FOV degrees) fits the subject (never 24 mm on faces)
- [ ] Aperture tier (wide open, stopped down, or deep focus) matches lighting and depth goal
- [ ] Focus point, camera distance, and layer falloff are explicitly anchored
- [ ] Flare color matches the light source and bokeh ovals are specified as vertical
- [ ] Tech tail matches mode (location plate vs. character/action) and ends with `Aspect ratio 2.39:1.`

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): image and video prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
