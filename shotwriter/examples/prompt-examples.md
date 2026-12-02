# Prompt Examples

Patterns, not templates: adapt every line to the actual scene.

## Contents
- [1. Single take, labeled layers](#1-single-take-labeled-layers)
- [2. The same shot as a prose paragraph](#2-the-same-shot-as-a-prose-paragraph)
- [3. Timed multishot composed from companion skills](#3-timed-multishot-composed-from-companion-skills)
- [4. Image-to-video, motion only](#4-image-to-video-motion-only)
- [5. Repairing a vague prompt](#5-repairing-a-vague-prompt)
- [6. Fight scene with `fighting`](#6-fight-scene-with-fighting)

---

## 1. Single take, labeled layers

Naturalistic, so no COLOR GRADE, WARDROBE or OUTPUT SETTINGS layer; color and wardrobe fold into LOCATION and LIGHTING.

```text
SCENE CONTEXT
A baker pulls the first tray of loaves from an oven in a small bakery at 5 a.m., alone, before opening.

ACTIVE REFERENCES
@char_baker = Baker — 50s, broad build, flour-dusted forearms. 100% matches the reference.

LOCATION MAP
Foreground: steel counter with scattered flour. Midground: baker at the oven. Background: dark shop window with a blue street glow. Camera at the counter, light from the oven mouth on the left.

FIRST FRAME
@char_baker in profile facing the oven, tray rack to his right, hands already on the tray handles.

FORMAT MODE
One continuous shot, the camera does not cut on its own.

OPTICS
Medium shot, 47° FOV, no drift mid-shot.

CAMERA
Handheld at chest height, 1 cm tremor, drifts a few centimetres toward him as the tray comes out.

ACTION
@char_baker drags the tray out over 2 seconds, steam rolls off the loaves, he sets it on the rack and taps the top of one loaf with two fingers, listening.

PHYSICS
The heavy tray sags his forearms; steam rises at about 0.5 m/s and curls toward the oven fan; flour lifts off the counter with each footfall.

LIGHTING
Single source: orange oven glow from the left at 3200K, key on his left cheek, the shop window cool and dim at 8500K, haze visible at 3 meters.

AUDIO
Oven fan hum, a metal tray scraping, the soft crackle of a cooling crust.

POSITIVE LOCKS
Baker's apron, flour pattern and loaf count stay identical throughout; the oven glow keeps its flicker rhythm.
```

## 2. The same shot as a prose paragraph

For generators that favor flowing text. The layer order is unchanged: shot + subject + action, camera, setting + light, audio, locks.

```text
At 5 a.m. in a small empty bakery before opening, a baker in his fifties with flour-dusted forearms pulls a heavy tray of loaves from the oven. He drags the tray out over two seconds as steam rolls off the crusts, sets it on the rack, and taps one loaf with two fingers, listening. Captured as a medium shot on a 47° lens with a handheld camera at chest height and a slight 1 cm tremor, the frame drifts forward at 1 km/h as the tray clears the oven mouth. A single orange oven glow at 3200K lights his left cheek while the shop window behind him stays cool and dim at 8500K, haze visible at three meters, flour lifting off the steel counter with each footfall. Oven fan hum, a metal tray scraping steel, and the faint crackle of a cooling crust fill the room. By the final frame, the tray rests centered on the rack with steam curling toward the fan; his apron, flour pattern, and loaf count stay identical throughout.
```

## 3. Timed multishot composed from companion skills

Which skill wrote what: beats and end states from `sequencing`; ACTING TASK blocks from `acting`; lens evidence from `anamorphic`; the character reference from a `fidicast` sheet. Shotwriter wrote the schema, timing grid, camera, light, locks. Companion text is inserted unchanged; the example blocks are shortened here only to show placement.

```text
SCENE CONTEXT
A sister confronts her brother in a kitchen at night about the missing deposit; he hides the bank envelope behind a fruit bowl.

ACTIVE REFERENCES
@char_mara = Mara — face, hair, build and grey cardigan from the character sheet. Sheet layout, backdrop and pose are not inherited.
@char_ilan = Ilan — face, hair, build and denim jacket from the character sheet. Sheet layout, backdrop and pose are not inherited.

ACTING TASK — MARA
[block written by the acting skill, inserted verbatim, keyed by timestamps]

ACTING TASK — ILAN
[block written by the acting skill, inserted verbatim, keyed by timestamps]

FORMAT MODE
Timed multishot, 10.0s total. Cuts only at the stated seconds, the camera does not cut on its own. FOV set per segment, no drift mid-segment.

0–4.0s — SHOT 1 — TWO-SHOT ACROSS THE TABLE, 47° FOV:
Camera at table height from the doorway, locked off. @char_mara stands at the sink on the left, @char_ilan sits at the table on the right, fruit bowl between them in the foreground, out of focus. @char_mara dries a plate; @char_ilan slides the envelope an inch under the bowl at 1.5s.
END STATE: Mara still at the sink, plate in hand, gaze on the bowl; Ilan's hand flat on the table.

4.0s HARD CUT

4.0–7.0s — SHOT 2 — MARA CLOSE-UP, 29° FOV:
Camera at her eye level, 1 m in front of her, locked off. @char_mara sets the plate down while her eyes stay on the envelope.
END STATE: plate on the rack, both hands on the counter edge, gaze on the envelope corner.

7.0s HARD CUT

7.0–10.0s — SHOT 3 — ILAN CLOSE-UP, 29° FOV:
Camera at his eye level, locked off. @char_ilan lifts the bowl an inch and sets it back over the envelope.
END STATE: bowl on the envelope, his hand resting on it.

LIGHTING
One pendant lamp above the table at 3200K, key from above and slightly left, window behind Mara cold and dark at 8500K.

STYLE
[lens-look lines from anamorphic: aperture, bokeh, flare, grain wording, per its output]

POSITIVE LOCKS
Wardrobe, table and fruit bowl stay identical in every shot; the envelope stays hidden under the bowl from 1.5s onward; the pendant lamp keeps one rhythm across cuts; FOV holds per segment.
```

## 4. Image-to-video, motion only

The start frame carries identity, room and light; the prompt carries only motion, camera, sound and locks.

```text
@Image 1 is the opening frame. She turns from the window toward the door over 2 seconds, her hand leaving the curtain last. Slow push-in, 1 km/h, ending on a medium close-up. Traffic hum from the street, a door latch clicking as she reaches it. Her face, hair and cardigan stay exactly as in @Image 1; the window light holds its direction.
```

## 5. Repairing a vague prompt

**Before**
> Cinematic epic shot of a detective in neon rain, very moody and sad, camera goes around him fast, 8K, in the style of a famous film noir director.

**Problems:** mood adjectives instead of visible evidence, emotion label, "fast" unmeasured, stacked style words up front, a director name, no first frame or end state.

**After** (dramatic redesign, if wanted, comes from `sequencing`; performance from `acting`; this is only the technical repair)
```text
SCENE CONTEXT
A detective stands under a neon sign on a rain-soaked street at night, reading a note.

FIRST FRAME
Medium shot, 47° FOV, he stands left of center on the wet pavement, note in both hands, gaze on the paper.

CAMERA
Slow orbit around him at 3 km/h, camera at chest height, ending behind his shoulder facing the street.

LIGHTING
Magenta neon from the sign above-right at 3200K, cold street lamp behind him at 5600K, rain visible only as backlit streaks through the neon beam, haze visible at 20 meters.

PHYSICS
Rain runs off the brim of his hat in a steady drip; puddles ripple under his boots with each shift of weight.

POSITIVE LOCKS
Same coat, hat and note throughout; the neon keeps its flicker rhythm; the orbit stays smooth and continuous.
```


## 6. Fight scene with `fighting`

**User input (vague):** "a boxing fight, one guy gets knocked out, cinematic."
**Routing:** Shotwriter stays master; calls `fighting` (boxing), `acting` (focus, one tactic per boxer), `anamorphic` (cinematic look). `sequencing` skipped (single exchange).

```text
SCENE CONTEXT
Two boxers in a lit ring at night, third round. Red-trunks boxer on the left, blue-trunks on the right, crowd dark behind the ropes.

FIRST FRAME
Medium wide 57° FOV, side-on to the ring. Both stand angled slightly side-on, left foot ahead, gloves tight against the cheekbones, chins tucked, weight bouncing on the balls of both feet.

FORMAT MODE
One continuous 5-second shot.

CAMERA
Eye-level at ring height, push-in at 0.2 km/h; both full bodies stay in frame. Medium wide 57° FOV, lens locked for the whole shot.

ACTION
In the first 1.5 seconds red's lead glove shoots out twice and snaps back to the cheek; blue's head slips an inch to the left.
By 3 seconds blue's right fist drives straight through, rear heel pivoting, and lands on red's jaw; red's head rotates, sweat sprays off his face.
By 5 seconds red's legs lose tension, he folds sideways, his right knee hits the canvas, then his glove; blue steps back with gloves up. The referee steps between them.
END STATE: red kneeling on the canvas, one glove down; blue standing with gloves up; referee between them.

PHYSICS
Heavy contact: head snaps with the punch, sweat and spit leave the face, canvas shudders as he lands.

AUDIO
Dull glove slaps, canvas thud, ropes creak, crowd roar swelling on the knockdown.

POSITIVE LOCKS
Same trunks and gloves throughout. FIGHT STYLE LOCK: both fighters punch only; every punch travels a straight or tight arc from the guard at the cheekbones and returns to it; feet stay light with small steps and pivots; chins stay tucked.
```

Which skill wrote what: stance geometry, beats, reactions, impact sounds and the lock from `fighting`; the boxers' focus targets would come from `acting` blocks above the timeline; lens look from `anamorphic`; format, camera, physics and timing from Shotwriter.
