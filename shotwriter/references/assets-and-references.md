# Assets and References

## Contents
- [Reference plus text](#reference-plus-text)
- [Tag naming](#tag-naming)
- [Declaring references in `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:`](#declaring-references-in-characters-environment-and-visual-look)
- [Priority and two-state objects](#priority-and-two-state-objects)
- [Image-to-video](#image-to-video)
- [Video references (character sheets, mood, and `videoedit` boundary)](#video-references-character-sheets-mood-and-videoedit-boundary)
- [Fixing one element in a good take](#fixing-one-element-in-a-good-take)
- [Character sheets as references](#character-sheets-as-references)

---

## Reference plus text

A reference image sets **appearance and identity**. Text sets **what happens** and locks critical details. Both are needed.

- Keep character text minimal: long appearance text conflicts with the image and degrades it.
- **Apparent age anchor (mandatory for people)**: Even with a `fidicast` sheet or photo reference, always include a brief apparent age bracket in `CHARACTERS:` (`in his early 30s`, `in her late 20s`, or the user's exact age such as `31-year-old`) plus clean/smooth skin finish when needed (`with smooth healthy skin`). Without a stated age in `CHARACTERS:`, distant framing, dusk/night contrast, film grain, or facial hair cause generators to drift characters 10–15 years older. Never write an unanchored `"@TAG exact age"` in `LOCKS:` without stating the age bracket in `CHARACTERS:`, and do not call out age-loaded features already on the reference (such as `hairline` or `beard` details).
- **Full character sheet (e.g., `fidicast`)**: declare in `CHARACTERS:` with a minimal role + age lock only—do not re-describe facial features or outfit details the sheet already carries:
  `@TAG is Name, a man in his early 30s — face, hair, build and outfit; 100% matches the reference.` (Put `"reference sheet layout, backdrop, and pose are not inherited"` in `LOCKS:`.)
- **Loose or single reference photo**: declare in `CHARACTERS:` with apparent age plus only the missing state/action-critical details:
  `@TAG is Name, in her late 20s — role wearing @wardrobe_tag, carrying @prop_tag; current state and voice (only if speaking); 100% matches the reference.` (Put `"reference pose, background, and lighting are not inherited"` in `LOCKS:`.)
- State critical small details (printed text, logos, exact color) in words even when visible on the reference; generators can drop them.
- Never place an `@tag` in a shot where that object is absent; the generator will try to force it into frame.
- Reference it, don't re-describe it: body text keeps only what the image cannot carry (how a cap opens, order of actions).

## Tag naming

Match the tool's syntax; never emit raw `@tags` into a generator whose tag support is unknown or absent.
1. **Tool supports named tags** (e.g., Higgsfield Elements, Kling Omni): use the user's explicit `@tag_name` exactly, letter for letter (`seedance-higgsfield.md`).
2. **Hand-uploaded numbered assets**: `@Image 1`, `@Image 2`... (or `@image1`, `@video1`, `@audio1`) in upload order, matching the tool's UI convention.
3. **Tagless tool or unconfirmed tag syntax**: write prose roles inside the prompt (`"the fisherman from the first attached character sheet"`) and list the `@tags` + attach order in the delivery header with a one-line swap note.

## Declaring references in `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:`

Instead of a separate reference header, place each `@tag` inside the section it defines, stating clearly what it controls:

```text
CHARACTERS: @char_hero is a courier in a grey cardigan @image2 carrying a leather satchel @image3; 100% matches the reference. @prop_product is a matte bottle with exact printed label and hinged flip-top cap.
ENVIRONMENT: Narrow wet alley @image4 with brick walls, iron fire escapes, and light haze at 15 meters.
VISUAL LOOK: @Image 5 sets the look only for 21.25–22.00s (button shape and printed label); warm tungsten key at 3200K...
```
Always state what each reference defines (`"is a ..."`, `"defines ..."`), never just `"use image 3"`. Pair character/wardrobe/location references with `"reference backdrop, lighting, and pose are not inherited"` in `LOCKS:` so studio backgrounds or static poses do not leak into the scene.

## Priority and two-state objects

- When references overlap, state priority concisely inside `LOCKS:` (or the section where it applies): which reference wins, for which part of the frame, for which seconds.
- Two states of one object get two references (declared in `CHARACTERS:`) and an exact replacement moment across a cut (`timing-and-continuity.md`).

## Image-to-video

The start frame already carries identity, setting, light and composition. Keep the canonical 8-section structure, while keeping `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:` minimal and strictly anchored to `@Image 1` so text never fights the start frame:
- **`GENERAL STYLE:`** concise medium and mood matching `@Image 1`.
- **`CHARACTERS:` / `ENVIRONMENT:` / `VISUAL LOOK:`** anchor to `@Image 1` (`"matches @Image 1; reference traits not re-described"`) plus only non-visible details (e.g., voice if speaking, motion blur).
- **`SHOT 1:` / `PERFORMANCE:`** carry what the frame cannot show: motion, what moves in what order and speed, one camera instruction, target-directed performance, and `END STATE:`.
- **`LOCKS:` / `SOUND:`** identity/light persistence matching `@Image 1`, cut lock, and sound (if audio-capable).

If the opening pose conflicts with the desired action, change the start frame, not the prose.

## Video references (character sheets, mood, and `videoedit` boundary)

- **Motion/camera transfer or subject/object swaps on an existing video** belong strictly to **`videoedit`** (standalone)—do not write edit/swap prompts in Shotwriter.
- **Finished 3–6 s video character sheet** (from `characterperformance`): tag it in `CHARACTERS:` as that character's voice, mannerisms, acting, and performance-style reference (`@Video 1 defines Name's voice, pace, mannerisms, and performance style only`), paired with a `fidicast` image sheet if identity needs extra locking, and state `"three-panel layout and gray backdrop are not inherited"` in `LOCKS:`.
- **Mood or pacing reference video**: do not reference the video file in the prompt; translate its light, color, camera rhythm, and physical action into `GENERAL STYLE:`, `VISUAL LOOK:`, and `SHOT n:`.
- **Extend / continue** (generating the next continuation from the end of a take): follow the `END STATE:` → matching `SHOT 1:` / start-frame rules in `timing-and-continuity.md` and `Image-to-video` above.

## Fixing one element in a good take

When one detail is wrong inside a good take (a misprinted label, a wrong button), do not rewrite the prompt. Grab that frame, fix only the detail in an image model, attach the corrected frame as a reference (`@Image 1`), state in `VISUAL LOOK:` or `CHARACTERS:` that `@Image 1` governs only those exact seconds and detail, and lock continuity in `LOCKS:`.

## Character sheets as references

A `fidicast` three-panel sheet is a **reference**, not a first frame. Tag it in `CHARACTERS:`, state what it defines (apparent age plus face, hair, build, outfit without re-describing facial/hairline traits), and put `"three-panel layout, gray backdrop, and pose are not inherited"` in `LOCKS:`. Crop the close-up panel if a single-face start frame is needed.
