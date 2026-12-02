# Concrete Prompt Examples (Input → Output)

All outputs are video character sheets: one locked-off shot, three panels (extreme close-up face, full body front with the head covered by a gray circle, full body back), shared timeline.

## Contents
- [Example 1: 5s photoreal, native speech, vague input](#example-1-5s-photoreal-native-speech-vague-input)
- [Example 2: 4s 2D anime, native speech](#example-2-4s-2d-anime-native-speech)
- [Example 3: 6s 3D stylized, external voice sync](#example-3-6s-3d-stylized-external-voice-sync)
- [Weak vs Strong](#weak-vs-strong)

---

## Example 1: 5s photoreal, native speech, vague input

### Input
User attaches a fidicast image sheet of a middle-aged ship engineer (weathered olive jumpsuit, gray-streaked black hair tied back, small scar through the left eyebrow) and writes: *"make her video sheet, she's tough but kind of tired."*

### Header (delivered above the prompt)
5 s, photoreal, native voice, no music. Attach: the image sheet. Tool: 16:9. Inferred profile (editable): planted stance, slow economical movement, signature gesture = thumb wipes the edge of her palm, dry low voice.

### Output
```text
A 5-second video character sheet in one continuous locked-off shot: a horizontal three-panel layout with thin white dividers on a seamless neutral gray backdrop, soft even studio lighting, photorealistic live-action. Panels stay fixed in size and position, nothing crosses a divider, no cuts, no camera movement.

The attached character sheet defines the character: a middle-aged woman, weathered olive work jumpsuit with rolled sleeves, gray-streaked black hair tied back, small scar through the left eyebrow, scuffed black boots. Keep that identity, outfit and layout.

Left panel, the most prominent: an extreme close-up of her face, forehead to chin filling the panel, the only visible front face. Frame 1 is mid-breath, gaze anchored past the lens as she hides her exhaustion from an off-camera superior. 0-1.5s: slow blink, low inhale deciding how to answer. 1.5-3.5s: she speaks, eyes checking both of the listener's eyes to test whether they buy her calm brush-off. 3.5-5s: lips close, holding steady contact to see the line land before a quiet nose exhale. Head within 15 degrees of front, mouth unobstructed.

Center panel: her full body from the front, head-to-toe, boots visible, the head covered by a solid gray circle matching the backdrop that follows the head. Weight planted, shoulders square and heavy. 0-1.5s: slight weight settle onto the left leg. 1.5-3.5s: right thumb wipes the left palm edge once slowly on "fine" to stay composed. 3.5-5s: arms drop and hang, shoulders ease half an inch on the exhale.

Right panel: her full body from behind, head attached, tied-back hair and jumpsuit back seam visible, same scale as center, performing the exact same motion simultaneously: the weight settle, thumb wipe at the left hip, shoulder ease, and jumpsuit fabric settling.

Voice and audio: the line comes only from the left panel's face, in a low, dry, tired alto with a flat even pace, softening at the end: "Everything's fine. It always is." Lips seal fully on "Everything's", "fine" and "always". Quiet room tone only, no background music.

Same woman identical in all three panels, one character per panel, panel framing and dividers fixed throughout; gaze actively engaged on the listener with natural blinking and unforced breathing. Clean frame from first frame to last: no on-screen text, no labels, no captions, no subtitles, no watermarks, no logos, and no UI overlays.
```

---

## Example 2: 4s 2D anime, native speech

### Input
Anime sheet of a cheerful courier girl (short teal bob, oversized yellow hoodie, white sneakers). Request: *"4 seconds, she's hyper and cocky."*

### Output
```text
A 4-second video character sheet in one continuous locked-off shot: a horizontal three-panel layout with thin white dividers on a seamless neutral gray backdrop, flat even lighting, high-craft 2D hand-drawn animation matching the sheet's line weight, palette and cel shadows, with clean line stability. Panels stay fixed, nothing crosses a divider, no cuts, no camera movement.

The attached character sheet defines her: a short teal bob with a side clip, large round amber eyes, an oversized yellow hoodie with a drawstring, white sneakers. Keep that design and layout.

Left panel, the most prominent: an extreme close-up of her face, forehead to chin filling the panel, the only visible front face. Frame 1 is mid-inhale as she sizes up an off-camera rival just past the lens, determined to rattle them before they speak. 0-1.5s: bright eyes lock onto the rival's eyes to read their footing, a quick sharp nod. 1.5-3s: she speaks fast with crisp anime mouth shapes, chin tipping up to press her advantage on "faster". 3-4s: holds unbroken eye contact across the silence to watch them react, followed by one quick blink.

Center panel: her full body from the front, head-to-toe, sneakers visible, the head covered by a solid gray circle matching the backdrop that follows the head. Bouncy weight on the toes. 0-1.5s: small rhythmic bounces, hoodie drawstring swinging. 1.5-3s: she jabs a thumb at her own chest on "faster". 3-4s: hands plant on hips, one hip out, holding ground.

Right panel: her full body from behind, head attached, bob and clip visible, same scale, performing the same bounces, thumb jab (seen at her right shoulder blade) and hip-out pose at the same moments, hoodie and hair swinging and settling with hand-drawn secondary motion.

Voice and audio: the line comes only from the left panel, in a bright fast quick-witted mezzo with rising pitch, hard punch on the last word: "You're late. I'm always faster." Lips seal on "late", "always" and "faster" at the beginning of each word. Quiet room tone, no background music.

The same girl identical in all three panels, exactly one character per panel, panel framing fixed; gaze stays actively locked on the rival with natural blinking and unforced breathing throughout. Clean frame from first frame to last: no on-screen text, no labels, no captions, no subtitles, no watermarks, no logos, and no UI overlays.
```
Lint: `--duration 4 --style 2d`.

---

## Example 3: 6s 3D stylized, external voice sync

### Input
3D stylized sheet of a gentle giant (gray-blue skin, huge knitted scarf, patched overalls) and an attached 6-second voice recording.

### Output
```text
A 6-second video character sheet in one continuous locked-off shot: a horizontal three-panel layout with thin white dividers on a seamless neutral gray backdrop, soft even studio lighting, feature-quality stylized 3D animation matching the attached sheet's proportions, shader softness and cloth micro-weave. Panels stay fixed, nothing crosses a divider, no cuts, no camera movement.

The attached character sheet defines him: a very tall broad gentle giant with gray-blue skin, a thick hand-knitted mustard scarf, patched denim overalls, bare oversized feet. Keep that design and layout.

Left panel, the most prominent: an extreme close-up of his face, forehead to chin filling the panel, the only visible front face. Frame 1 is mid-exhale with eyes lowered toward a tiny off-camera listener far below, careful not to frighten them with his size. 0-2s: slow blink, eyes rising gently to check the listener's face for reassurance. 2-4.5s: he speaks in tight sync with the attached recording, holding soft, steady eye contact and checking after each phrase whether the listener is still comfortable. 4.5-6s: settles quietly, mouth closing naturally as he waits for their answer, gaze staying steady on the same spot. Head within 15 degrees of front, mouth unobstructed.

Center panel: his full body from the front, head-to-toe, bare feet visible, the head covered by a solid gray circle matching the backdrop that follows the head. Slow heavy weight. 0-2s: a gentle sway from foot to foot. 2-4.5s: he lowers one huge open hand toward the floor line and turns the palm up to put them at ease. 4.5-6s: the hand rests on the scarf end and the shoulders ease down.

Right panel: his full body from behind, head attached, the scarf tail and patched overall seat visible, same scale, performing the same sway, lowered open hand and settle at the same moments, the scarf swinging and slowly settling.

Audio: the attached voice recording is the sole and complete audio source; he speaks in tight sync with every syllable; no additional audio, no music, no extra dialogue, no sound effects. Lips seal fully on every b, p and m in the recording.

The same giant identical in all three panels, exactly one character per panel, panel framing fixed; gaze stays actively engaged on the listener with natural blinking and unforced breathing throughout. Clean frame from first frame to last: no on-screen text, no labels, no captions, no subtitles, no watermarks, no logos, and no UI overlays.
```
Lint: `--duration 6 --style 3d --external-audio`.

---

## Weak vs Strong

### Weak (common failures)
> A video of my character from the sheet talking and looking cool and tough, cinematic.

Problems: no layout, no panels, no face/body/back split, no timing, no voice, no gesture, no locks, "cinematic" invites camera moves and a scene.

### Strong
Follows the structure above: layout lock first; identity once; the face panel as an extreme close-up with timed beats; the front body with the gray circle; the back view mirroring the same motion; a voice and one verbatim line; fixed-frame and clean-frame locks.
