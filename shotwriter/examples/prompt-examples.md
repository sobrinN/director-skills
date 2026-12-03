# Prompt Examples

Patterns, not templates: adapt every line to the actual scene while preserving the exact 8-section structure.

## Contents
- [1. Single take, canonical 8-section format](#1-single-take-canonical-8-section-format)
- [2. Same shot with tagless prose & bracket camera cues (e.g., Hailuo / video-only)](#2-same-shot-with-tagless-prose--bracket-camera-cues-eg-hailuo--video-only)
- [3. Timed multishot composed from companion skills](#3-timed-multishot-composed-from-companion-skills)
- [4. Image-to-video, motion anchored to opening frame](#4-image-to-video-motion-anchored-to-opening-frame)
- [5. Repairing a vague prompt](#5-repairing-a-vague-prompt)
- [6. Fight scene with `fighting` + `acting` + `anamorphic`](#6-fight-scene-with-fighting--acting--anamorphic)

---

## 1. Single take, canonical 8-section format

```text
GENERAL STYLE: Cinematic film, quiet observational pre-dawn realism.

CHARACTERS: @char_baker is a baker in his 50s with a broad build, flour-dusted forearms, and a heavy canvas apron; 100% matches the reference.

ENVIRONMENT: Small brick-oven bakery interior at 5 a.m. before opening. Foreground: stainless steel counter dusted with scattered flour. Midground: @char_baker positioned beside the wide oven mouth and cooling rack. Background: dark front shop window catching a dim blue pre-dawn street glow, light steam haze visible at 3 meters.

VISUAL LOOK: Single warm practical key from the open oven mouth at 3200K hitting his left cheek and forearms, cool pre-dawn window fill behind him at 8500K. Kodak Vision3 500T film look with fine natural grain, warm terracotta and cool slate palette, rich shadow depth around the unlit shelves, natural 1/48s motion blur.

SHOT 1: (0.0–6.0s, one continuous shot) — Medium shot, eye-level handheld at chest height with a 1 cm tremor, 47° FOV, drifting forward at 1 km/h as the tray clears the oven mouth. @char_baker stands in profile facing the oven, tray rack to his right, gloved hands gripping the tray handles; he drags the heavy loaf tray out over 2 seconds as steam rises at 0.5 m/s and curls toward the exhaust fan, sets it on the rack, and taps one loaf crust with two fingers. Warm oven light shifts across the rising flour dust and steam plumes. END STATE: Tray centered on the rack, steam curling upward, @char_baker's fingers resting lightly on the loaf crust.
PERFORMANCE: Unspoken business to check whether the first batch baked evenly before opening; keeps his shoulders steady under the tray's weight, lowers his chin to listen to the crust hollow out, and locks his gaze on the blistered top edge.

LOCKS: Same @char_baker identity, flour pattern on his apron, and loaf count throughout; reference backdrop, lighting, and pose are not inherited; oven glow keeps its steady flicker rhythm; heavy tray inertia sags his forearms and footfalls lift thin flour dust; one continuous shot, the camera does not cut on its own, locked 47° FOV with no drift; no subtitles, no on-screen text, no watermarks, no logos.

SOUND: Low oven fan hum, iron tray scraping steel rails, crisp hollow tap on baked crust, soft cooling crackle, quiet exhaled breath.
```

---

## 2. Same shot with tagless prose & bracket camera cues (e.g., Hailuo / video-only)

Keeps the exact labeled sections while adapting internal syntax: prose character roles instead of raw `@tags`, Hailuo bracketed camera commands inside `SHOT 1:`, and `SOUND:` omitted for a video-only generator (with attach order listed in the delivery header).

```text
GENERAL STYLE: Cinematic film, quiet observational pre-dawn realism.

CHARACTERS: The baker from the first attached reference image, a broad-shouldered man in his 50s with flour-dusted forearms and a heavy canvas apron; 100% matches the reference.

ENVIRONMENT: Small brick-oven bakery interior at 5 a.m. before opening. Foreground: stainless steel counter dusted with scattered flour. Midground: the baker beside the wide oven mouth and cooling rack. Background: dark front shop window catching a dim blue pre-dawn street glow, light steam haze visible at 3 meters.

VISUAL LOOK: Single warm practical key from the open oven mouth at 3200K hitting his left cheek and forearms, cool pre-dawn window fill behind him at 8500K. Kodak Vision3 500T film look with fine natural grain, warm terracotta and cool slate palette, rich shadow depth, natural 1/48s motion blur.

SHOT 1: (0.0–6.0s, one continuous shot) — Medium shot, eye-level at chest height, 47° FOV, subtle forward drift [Push in]. The baker stands in profile facing the oven with hands gripping the tray handles, pulls the heavy tray of loaves out over 2 seconds as steam rises at 0.5 m/s, sets it onto the rack, and taps one loaf crust with two fingers while warm oven spill glides across the rising steam. END STATE: Tray centered on the rack, steam curling toward the fan, baker's fingertips resting on the crust.
PERFORMANCE: Practical morning check on the first bake; keeps his forearms braced against the tray's weight and aims his gaze squarely at the crust seam while testing its hollow ring.

LOCKS: Same baker identity, apron flour marks, and loaf count throughout; reference backdrop, lighting, and pose are not inherited; oven glow keeps its steady flicker rhythm; grounded tray inertia and rising steam physics; one continuous shot, the camera does not cut on its own, locked 47° FOV with no drift; no subtitles, no on-screen text, no watermarks, no logos.
```

---

## 3. Timed multishot composed from companion skills

Which skill wrote what: beats and end states from `sequencing`; `acting` Ladder compiled directly into each shot's `PERFORMANCE:` line (no separate `ACTING TASK` header); optical/photochemical look from `anamorphic` split cleanly into `VISUAL LOOK:` and `SHOT n:`; character sheets from `fidicast`. Delivery header carries `sequencing`'s Story Goal / Value Shift Arc summary.

```text
GENERAL STYLE: Cinematic drama, quiet domestic tension with anamorphic film character.

CHARACTERS: @char_mara is Mara, in her early 30s, wearing a worn grey knit cardigan; 100% matches the reference character sheet. @char_ilan is Ilan, in his mid-30s, wearing a faded indigo denim jacket; 100% matches the reference character sheet. @prop_envelope is a thick white bank envelope with a torn corner.

ENVIRONMENT: Small tiled kitchen at night. Foreground: wooden dining table with a ceramic fruit bowl filled with apples. Midground: @char_ilan seated at the right edge of the table, @char_mara standing left at the porcelain sink with a dish towel. Background: dark rain-streaked window looking onto an empty street.

VISUAL LOOK: Overhead pendant lamp at 3200K casting warm key from above-left across the table and Mara's cardigan, cool 8500K night fill at the dark window behind her. Tungsten-balanced 500-speed colour negative film grain (Kodak Vision3 500T look), muted slate and warm amber palette, deep shadow contrast in the corners, subtle highlight bloom and natural 1/48s motion blur.

SHOT 1: (0.0–4.0s) — Two-shot across the kitchen table, camera at table height from the doorway, locked off, 47° FOV, stopped down for crisp edge-to-edge clarity with focus locked on the ceramic bowl and subtle vertical oval bokeh on distant window reflections. @char_mara dries a ceramic plate at the sink on the left while @char_ilan sits right; at 1.5s he slides @prop_envelope an inch beneath the base of the fruit bowl as pendant shadows shift across his knuckles. END STATE: @char_mara motionless at the sink holding the plate, gaze locked on the bowl; @char_ilan's palm flat on the table beside it.
PERFORMANCE: Shared unspoken direction to keep the evening ordinary and smooth. Mara (0.0–4.0s): keeps drying the plate at steady rhythm to mask her suspicion, stealing a quick downward check on Ilan's moving wrist and locking onto the white corner beneath the bowl before he catches her looking. Ilan (0.0–4.0s): uses casual table posture to mask urgency, watching Mara's shoulder line rather than her eyes to verify she stays turned toward the sink while sliding @prop_envelope out of sight.

SHOT 2: (4.0–7.0s, HARD CUT at 4.0s) — Close-up on @char_mara, camera at eye level 1.2 m away, locked off, 29° FOV, stopped down with focus sharp on her near eye and subtle vertical oval highlights on the wet window glass behind her. @char_mara sets the dry plate onto the rack over 2 seconds while warm pendant light grazes the bridge of her nose and dark shadows hold the kitchen corner. END STATE: Plate seated in the rack, both of Mara's hands resting on the counter edge, gaze fixed toward the fruit bowl off-frame right.
PERFORMANCE: Mara (4.0–7.0s): tests whether Ilan realizes he was seen; steadies her grip on the counter edge, checks both of his eyes off-frame then snaps down to the envelope corner to weigh whether to call him out or let him dig deeper.

SHOT 3: (7.0–10.0s, HARD CUT at 7.0s) — Close-up on @char_ilan, camera at eye level across the table, locked off, 29° FOV, focus locked sharply on @char_ilan's eyes and hand over the bowl with a faint warm-orange horizontal streak flare off the overhead pendant rim. @char_ilan lifts the ceramic fruit bowl one inch and sets it cleanly back down directly over @prop_envelope, shielding the torn white corner completely. END STATE: Ceramic fruit bowl centered squarely over the hidden envelope, @char_ilan's hand resting calmly on the bowl rim.
PERFORMANCE: Ilan (7.0–10.0s): commits to bluffing her out; shifts his eyes up from the bowl straight into Mara's gaze off-frame left to gauge whether she challenges him, keeping his shoulders dropped and breathing unforced.

LOCKS: Same @char_mara and @char_ilan identity, grey cardigan, denim jacket, kitchen geometry, and fruit bowl across all shots; reference sheet layout, neutral backdrop, and pose are not inherited; @prop_envelope stays hidden beneath the bowl from 1.5s onward and fully covered at 10.0s; pendant lamp holds one direction and rhythm across cuts; cuts only at 4.0s and 7.0s, the camera does not cut on its own; locked FOV per segment with no drift; natural blinking and unforced breathing continue throughout; no subtitles, no on-screen text, no watermarks, no logos.

SOUND: Wet dishcloth wiping ceramic, faint paper sliding over varnished wood at 1.5s, ceramic plate clicking into the rack at 4.8s, heavy bowl settling onto wood at 8.5s, quiet refrigerator hum; no music.
```

---

## 4. Image-to-video, motion anchored to opening frame

Keeps the exact 8-section structure while letting `@Image 1` govern appearance, setting, and lighting without contradictory re-description.

```text
GENERAL STYLE: Cinematic film, quiet natural drama matching @Image 1.

CHARACTERS: Woman matching @Image 1 in face, hair, build, and cardigan; reference traits not re-described.

ENVIRONMENT: Room, window curtain, and interior background matching @Image 1 exactly.

VISUAL LOOK: Natural window daylight direction, color palette, contrast, and fine grain matching @Image 1, with smooth 1/48s motion blur during movement.

SHOT 1: (0.0–4.0s, one continuous shot) — Opening frame matches @Image 1 with her beside the window curtain. Smooth slow push-in at 1 km/h ending on a medium close-up, 47° FOV. She turns away from the window toward the wooden door over 2 seconds, her left hand leaving the linen curtain last as shifting window spill moves across her sleeve, then steps toward the latch. END STATE: Medium close-up of her facing the door, right hand reaching the brass latch.
PERFORMANCE: Quiet resolve to leave before an argument starts; shifts her gaze from the street outside to the brass door latch to gauge how soon she can slip out while keeping her eyes forward.

LOCKS: Face, hair, cardigan, room layout, and window light direction match @Image 1 throughout; curtain swings gently and settles with realistic fabric weight; one continuous shot, the camera does not cut on its own, locked 47° FOV with no drift; no subtitles, no on-screen text, no watermarks, no logos.

SOUND: Distant muffled street traffic hum, soft linen curtain rustle, light footsteps on floorboards, brass door latch clicking softly at 3.8s.
```

---

## 5. Repairing a vague prompt

**Before**
> Cinematic epic shot of a detective in neon rain, very moody and sad, camera goes around him fast, 8K, in the style of a famous film noir director.

**Problems:** mood adjectives instead of visible evidence, emotion label (`sad`), unmeasured `"fast"`, empty hype (`epic`, `8K`), a director-style reference, wrong layout, no first frame or end state.

**After** (canonical 8-section technical repair; dramatic beat redesign, if wanted, comes from `sequencing`; deeper performance from `acting`)

```text
GENERAL STYLE: Cinematic film, rain-slicked nocturnal neo-noir.

CHARACTERS: Detective in his 40s wearing a soaked charcoal trench coat and dark felt fedora, gripping a folded handwritten paper note in both hands.

ENVIRONMENT: Narrow rain-soaked urban street at night. Foreground: wet asphalt puddles mirroring signage. Midground: detective standing left of center under an overhang. Background: glowing storefront glass and distant traffic lights softened by haze visible at 20 meters.

VISUAL LOOK: Magenta neon sign above-right at 3200K casting sharp pink-amber rim across his hat brim and coat shoulder, cold overhead street lamp behind him at 5600K backlighting falling rain streaks. Kodak Vision3 500T film look with fine shadow grain, charcoal and magenta-cyan palette, deep shadow contrast, natural 1/48s motion blur.

SHOT 1: (0.0–5.0s, one continuous shot) — Medium shot, camera at chest height, 47° FOV, smooth orbit around him at 3 km/h moving from his front-left into an over-the-shoulder angle facing down the street. He stands left of center holding the folded note open while backlit rain streaks drop through the magenta beam, lowers the note to pocket height at 3.5s, and turns his head slightly toward the dark alley mouth ahead. END STATE: Camera settled behind his right shoulder facing the wet street, note folded in his lowered right hand.
PERFORMANCE: Unspoken goal to verify an address before the trail goes cold; scans the ink lines twice to match the street number, then checks the dark alley entrance ahead to spot movement before stepping off the curb.

LOCKS: Same detective coat, fedora hat, and note throughout; neon sign keeps a steady glow rhythm; rain runs off his hat brim in steady drips and puddles ripple beneath his boots; one continuous shot, the camera does not cut on its own, smooth orbit with locked 47° FOV and no drift; no subtitles, no on-screen text, no watermarks, no logos.

SOUND: Steady rain pattering on felt brim and wet pavement, muffled distant tires on wet asphalt, wet paper folding crisply at 3.5s.
```

---

## 6. Fight scene with `fighting` + `acting` + `anamorphic`

**User input (vague):** `"a boxing fight, one guy gets knocked out, cinematic."`
**Routing:** Shotwriter stays master; calls `fighting` (boxing), `acting` (fighter tactics/focus in `PERFORMANCE:`), `anamorphic` (57° wide-angle cinema look in `VISUAL LOOK:` and `SHOT 1:`). `sequencing` skipped (single decisive exchange).

```text
GENERAL STYLE: Cinematic sports drama, gritty championship boxing ring realism.

CHARACTERS: Red-trunks boxer (left) and blue-trunks boxer (right), both wearing laced leather boxing gloves, glistening with sweat; third-man referee at the edge of the ropes.

ENVIRONMENT: Smoke-hazed indoor boxing arena at night. Foreground: taut ring ropes crossing the lower edge. Midground: scuffed canvas ring mat where both boxers square up. Background: dark spectator tiers falling off behind overhead ring spotlights, haze visible at 12 meters.

VISUAL LOOK: Harsh overhead ring rigs at 5600K carving bright specular highlights across wet shoulders against deep indigo arena shadows. Tungsten-balanced 500-speed colour negative film look (Kodak Vision3 500T), fine dark-area grain, canvas ivory and deep shadow palette, high punchy contrast, subtle warm highlight bloom and crisp 1/48s motion blur on glove swings.

SHOT 1: (0.0–5.0s, one continuous shot) — Medium wide shot, eye-level at ring height side-on to the boxers, 57° FOV with anamorphic rectilinear character and lens locked for the whole shot, subtle push-in at 0.2 km/h keeping both full bodies in frame; stopped down aperture with focus locked sharply on the space between their guards and subtle vertical oval bokeh on distant arena lights. Opening frame: both stand angled slightly side-on, left foot ahead, gloves tight against cheekbones, chins tucked, bouncing lightly on the balls of both feet. Between 0.0–1.5s, red's lead glove shoots out twice and snaps back to the cheek while blue's head slips an inch left. By 3.0s, blue's right fist drives straight through as his rear heel pivots and lands squarely on red's jaw; red's head rotates sharply and sweat sprays through the overhead beam. By 5.0s, red's legs fold sideways, his right knee hits the canvas followed by one glove while blue steps back with gloves held high and the referee steps between them. END STATE: Red kneeling on the canvas with one glove down; blue standing upright with gloves raised at guard; referee stepping between them.
PERFORMANCE: Red (0.0–3.0s): probes to measure blue's guard distance and push him onto the ropes, locking eyes on blue's chest center to read shoulder twitches. Blue (0.0–5.0s): waits out red's double lead to catch the over-extension window, tracking red's front shoulder until the jaw opens, then stepping clear to track the referee's hands cleanly.

LOCKS: Same trunks, gloves, referee, and ring geometry throughout; heavy contact physics as red's head snaps, sweat sprays off the jaw, and canvas shudders under the knee drop; one continuous shot, the camera does not cut on its own, locked 57° FOV with no drift; no subtitles, no on-screen text, no watermarks, no logos. FIGHT STYLE LOCK: both fighters punch only; every punch travels a straight or tight arc from the guard at the cheekbones and returns to it; feet stay light with small steps and pivots; chins stay tucked.

SOUND: Sharp leather-on-leather glove snaps, heavy wet thud on jaw impact at 2.9s, canvas thump and rope creak as red drops, arena crowd roar swelling on the knockdown.
```
