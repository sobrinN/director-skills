# Assets and References

## Contents
- [Reference plus text](#reference-plus-text)
- [Tag naming](#tag-naming)
- [ACTIVE REFERENCES lines](#active-references-lines)
- [Priority and two-state objects](#priority-and-two-state-objects)
- [Image-to-video](#image-to-video)
- [Video references (character sheets, mood, and `videoedit` boundary)](#video-references-character-sheets-mood-and-videoedit-boundary)
- [Fixing one element in a good take](#fixing-one-element-in-a-good-take)
- [Character sheets as references](#character-sheets-as-references)

---

## Reference plus text

A reference image sets **appearance and identity**. Text sets **what happens** and locks critical details. Both are needed.

- Keep character text minimal: long appearance text conflicts with the image and degrades it.
- **Full character sheet (e.g., `fidicast`)**: use a minimal role lock only—do not re-describe facial features or outfit details the sheet already carries:
  `@TAG = Name — face, hair, build and outfit. Sheet layout, neutral backdrop and pose are not inherited.`
- **Loose or single reference photo**: state only the missing state/action-critical details:
  `@TAG = Name — role + current state + action-critical details + voice (only if speaking). 100% matches the reference. Reference pose, background and lighting are not inherited.`
- State critical small details (printed text, logos, exact color) in words even when visible on the reference; generators can drop them.
- Never place an `@tag` in a shot where that object is absent; the generator will try to force it into frame.
- Reference it, don't re-describe it: body text keeps only what the image cannot carry (how a cap opens, order of actions).

## Tag naming

Match the tool's syntax; never emit raw `@tags` into a generator whose tag support is unknown or absent.
1. **Tool supports named tags** (e.g., Higgsfield Elements, Kling Omni): use the user's explicit `@tag_name` exactly, letter for letter (`seedance-higgsfield.md`).
2. **Hand-uploaded numbered assets**: `@Image 1`, `@Image 2`... (or `@image1`, `@video1`, `@audio1`) in upload order, matching the tool's UI convention.
3. **Tagless tool or unconfirmed tag syntax**: write prose roles inside the prompt (`"the fisherman from the first attached character sheet"`) and list the `@tags` + attach order in the delivery header with a one-line swap note.

## ACTIVE REFERENCES lines

Open reference-heavy labeled prompts with `ACTIVE REFERENCES` (right after `SCENE CONTEXT`, or first if the platform prefers reference-first order), one line per reference saying exactly what it defines:
```text
ACTIVE REFERENCES
@char_hero = Hero — face, hairstyle, tooth shape and shade, build and pajamas. Reference pose, background and lighting are not inherited.
@prop_product = Product — exact body, proportions, printed text and the hinged flip-top cap.
@Image 1 = Corrected frame — authoritative ONLY for 21.25–22.00s: camera angle, button shape, printed labels.
```
Always state what each reference defines (`"defines ... only"`), never just `"use image 3"`. The `"not inherited"` clause stops a reference's pose, neutral backdrop or lighting from leaking into the shot.

## Priority and two-state objects

- Add `REFERENCE PRIORITY` when references overlap: which one wins, for which part of the frame, for which seconds.
- Two states of one object get two references and an exact replacement moment across a cut (`timing-and-continuity.md`).

## Image-to-video

The start frame already carries identity, setting, light and composition. The prompt should carry only:
- **motion**: what moves, in what order, at what speed;
- **camera**: one instruction;
- **sound and dialogue**, if supported;
- **what the frame cannot show**: what happens next, end state, and locks.

Do not re-describe what is already visible in the frame; contradictions between text and image make the generator choose unpredictably. If the opening pose conflicts with the desired action, change the frame, not the prose.

## Video references (character sheets, mood, and `videoedit` boundary)

- **Motion/camera transfer or subject/object swaps on an existing video** belong strictly to **`videoedit`** (standalone)—do not write edit/swap prompts in Shotwriter.
- **Finished 3–6 s video character sheet** (from `characterperformance`): tag it in `ACTIVE REFERENCES` as that character's voice, mannerisms, acting, and style reference (`@Video 1 = Character — voice, pace, mannerisms, and performance style only; three-panel layout and gray backdrop are not inherited`), paired with a `fidicast` image sheet if identity needs extra locking.
- **Mood or pacing reference video**: do not reference the video file in the prompt; translate its light, color, camera rhythm, and physical action into Shotwriter's visible layers.
- **Extend / continue** (generating the next continuation from the end of a take): follow the `END STATE` → matching `FIRST FRAME` / start-frame rules in `timing-and-continuity.md` and `Image-to-video` above.

## Fixing one element in a good take

When one detail is wrong inside a good take (a misprinted label, a wrong button), do not rewrite the prompt. Grab that frame, fix only the detail in an image model, attach the corrected frame as a reference, and bind it to the seconds where it appears (see the `@Image 1` line above).

## Character sheets as references

A `fidicast` three-panel sheet is a **reference**, not a first frame. Tag it, state what it defines (face, hair, build, outfit) and that its layout, backdrop and pose are not inherited. Crop the close-up panel if a single-face start frame is needed.
