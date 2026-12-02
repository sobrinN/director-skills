# Troubleshooting and Model Adapters

## Contents
- [Symptom-to-Fix Diagnostic Table](#symptom-to-fix-diagnostic-table)
- [Optional Model & Platform Adapters](#optional-model--platform-adapters)

---

## Symptom-to-Fix Diagnostic Table

When a user tests a generated 3–6s clip and reports a specific flaw, patch only the failing section instead of rewriting the entire prompt.

| Symptom in Rendered Clip | Likely Root Cause | Surgical Prompt Fix |
| :--- | :--- | :--- |
| **Panels merge, resize, or the layout is ignored** | Layout lock buried or too long | Move the layout sentence into the first two sentences; add *"panels stay fixed in size and position; nothing crosses a divider"*. |
| **A face shows in the center (front body) panel** | Gray circle not specified as following the head | Write *"a solid gray circle matching the backdrop covers the head and follows it for the whole clip"*; no facial description in that panel. |
| **Body motion differs between center and back panels** | Two separate motion descriptions | Write the body beats once on the shared timeline and say the back view shows *"the same motion seen from behind"*. |
| **Camera moves or panels cut** | Camera language leaked in | Remove push/pan words; keep *"one continuous locked-off shot, no cuts"*. |
| **Face panel not prominent or not extreme close-up** | Framing vague | Write *"extreme close-up, forehead to chin fills the left panel"* and make the other panels narrower or equal, never larger. |
| **Duplicate characters inside a panel** | Missing single-instance line | Add *"exactly one character per panel"*. |
| **Face or outfit drifts mid-clip** | Subject anchors too vague, or head turns too far (>30°) | Add concrete garment/face landmarks in the Subject Anchor and constrain head turns to *"within 15–20 degrees either side of front."* |
| **Captions, subtitles, or random text appear on screen** | Missing clean-frame guardrail or bracketed stage tags left inside quoted speech | Strip all `[tags]` out of the quoted dialogue and place the clean-frame no-text sentence right after the Speech block. |
| **Lips mush or fail to close on `b/p/m` words** | Line too long for 3–6s, or articulation not specified | Trim dialogue to fit the word budget (≤2.8 words/sec) and explicitly name 2–4 bilabial words where both lips press cleanly together. |
| **Speech gets cut off before the last word** | Dialogue exceeds clip duration or includes an unbudgeted pause | Reduce word count by 2–4 words, remove mid-line pauses, or increase clip duration to 5–6s. |
| **Character looks stiff or "wakes up" awkwardly on frame 1** | Static opening or surface muscle/emotion cues | Rewrite Frame 1 to start mid-breath/mid-motion and replace emotion labels or brow/smirk cues with an active `acting` tactic aimed at a visible gaze target, plus breath and shoulder/hand business. |
| **Eyes dart weirdly or stare uncannily** | Eye-line not specified | Lock gaze explicitly: either *"eyes fixed slightly past camera-left on an off-screen partner"* or *"steady direct eye contact into the lens with one natural blink."* |
| **Mouth gets hidden mid-line** | Hair, collar, hand gesture, or prop crosses the lower face | Explicitly instruct that the mouth stays unobstructed throughout and name the interfering element (*"hair stays tucked behind the cheek; hands remain below chest level"*). |
| **Stylized sheet turns photoreal (or live-action turns plastic/CGI)** | Style vocabulary conflicts with the character sheet | Audit every texture/camera phrase against the character's medium in `references/style-camera-and-lighting.md` and remove conflicting terms. |
| **Unwanted cinematic music or loud ambient noise drowns voice** | Audio cleanliness not locked | Add *"No background music, no soundtrack, no added sound effects; voice cleanly foregrounded over quiet room tone."* |
| **Moderation false positive on action/props** | Aggressive weapon/combat phrasing or blurry face in reference image | Check that the reference sheet face is crisp; reframe prop handling as neutral, display-like, or non-violent (no aiming at a person, no strikes). |

---

## Optional Model & Platform Adapters

Keep the base prompt model-agnostic by default. Apply these lightweight formatting adjustments **only** when the user explicitly names their target platform:

- **Seedance (reference-tagged workflow):**
  - Prepend a brief reference-binding line mapping attachments to tags (e.g., `@Image 1 = character sheet (identity, wardrobe, style and three-panel layout); @Video 1 = voice reference (sole audio source)`).
  - If using an attached voice clip, match the prompt runtime to the exact whole-second length of `@Video 1` (3, 4, 5, or 6 seconds).
- **Veo (native dialogue & sound):**
  - Keep spoken lines clearly quoted with colon attribution (`She says in a dry, quiet alto: "..."`) and describe vocal delivery and room acoustics directly next to the quote. Avoid verbose negative lists—Veo responds best to crisp positive visual and audio descriptions.
- **Kling / Runway (image-to-video / element-driven):**
  - Lead immediately with camera framing and the primary physical action in the first sentence; keep total prompt length tight (~120–220 words) so core motion beats receive maximum weight.
  - When pairing with a separate lip-sync pass afterward, write the base clip in **Silent Performance mode** (natural breathing, head turns, and target-directed eye-work/posture shifts with mouth relaxed) or specify mouth articulation if using native audio.

---
