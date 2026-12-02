---
name: characterperformance
description: Standalone skill that writes the prompt for a 3 to 6 second VIDEO CHARACTER SHEET in the fidicast three-panel format (neutral gray backdrop; left panel extreme close-up of the face as the most prominent view, center panel full body front with the head covered by a gray circle, right panel full body back) capturing how the character acts, moves, speaks and sounds (style, voice, mannerisms, acting) to teach AI video generators how they perform. Calls acting to ground the performance in real motive, obstacle, and target-directed eye-work. Use when the user supplies a character sheet or image (or describes a character, even vaguely) and wants this performance reference video or animation-style clip. Not for full scenes or fights (shotwriter), image sheets (fidicast) or video edits (videoedit).
---

# Character Performance — The Video Character Sheet

Writes one prompt for a **3–6 second video character sheet**: the fidicast three-panel sheet brought to life. The video captures the character's **look, voice, acting and way of moving** in one clip, so the user can later attach it to an AI video generator as the reference for how this character performs.

**When this skill is used:** the user hands over an image character sheet (ideally a `fidicast` sheet), another character image, or only a description or vague idea, and wants a short video that shows who this character is in motion. It works standalone from the rest of the pipeline, and **calls `acting`** (Step 3b) to ground the character's performance in real motive, obstacle, and target-directed eye-work; it never needs `shotwriter`, `sequencing` or `anamorphic`.

**Scope boundary:** writes and refines this video prompt only. Do not write image character sheets (that is `fidicast`), scene prompts (that is `shotwriter`), or audio or editor tutorials.

---

## The video-sheet format (fixed)

One continuous, locked-off shot of a horizontal three-panel layout, thin clean white dividers, seamless **neutral gray** backdrop, soft even studio lighting (set `16:9` in the video tool; never write the aspect ratio in the prompt):

```text
┌─────────────────┬───────────────┬───────────────┐
│   EXTREME       │    (gray      │     (back     │
│   CLOSE-UP      │    circle)    │     of head)  │
│   of the FACE   │   ┌───────┐   │   ┌───────┐   │
│   (only front   │   │ Front │   │   │ Back  │   │
│   face, most    │   │ body  │   │   │ body  │   │
│   prominent)    │   └───────┘   │   └───────┘   │
└─────────────────┴───────────────┴───────────────┘
      LEFT              CENTER          RIGHT
```

- **Left, extreme close-up of the face**: forehead to chin fills the panel, eyes and mouth clearly readable, a sliver of collar at most. This is the **only visible front face** and the most prominent panel. The face performs here: speech, gaze, blinks, micro-expressions.
- **Center, full body front, no face**: dead-on front view, full footwear visible, the head covered by a **solid flat gray circle matching the backdrop** that follows the head as it moves; neck and collar stay natural. The body performs here: posture, weight shifts, hands, signature gesture.
- **Right, full body back**: dead-on rear view, head attached, back of hair, rear garment and footwear visible. It shows the **same body motion** as the center panel, seen from behind.
- All three panels run on **one shared timeline**: the gesture the front body makes at 2 s is the same gesture the back view makes at 2 s, timed to the words the face is saying.

Why this format: one front face prevents identity drift, the circle avoids a second low-resolution face, the gray backdrop and flat light keep the reference clean for later relighting, and the three views give a generator the face, the front silhouette and the back silhouette in motion.

---

## Workflow

```markdown
Prompt Build Progress:
- [ ] Step 1: Read inputs (sheet or character reference, duration 3-6s, line, audio mode)
- [ ] Step 2: Extract identity anchors and medium (once)
- [ ] Step 3: Design the performance profile and budget beats and dialogue
- [ ] Step 3b: Call `acting` (motive, personal goal, obstacle, target-directed eye-work)
- [ ] Step 4: Assemble the video-sheet prompt
- [ ] Step 5: Lint with scripts/lint_prompt.py, fix, deliver
```

### Step 1: Read Inputs

Inputs are often vague or partial. Take what is given and fill the rest with defaults; ask at most 2-3 short questions, only about things that would change the clip.

| Input | Accepted forms | Default if missing |
| :--- | :--- | :--- |
| **Character** | Image character sheet (best), any character image(s), a written description, or a vague idea ("a grumpy old wizard") | If only text/vague: invent the minimum concrete look (age, build, hair, key garments, medium) and say so in the header. If the user wants a locked identity, suggest `fidicast` to make a sheet first, but do not block |
| **Duration** | 3 to 6 s | **5 s** |
| **Line and voice** | A spoken line, or none | One short line that reveals personality, in the user's language; or silent mode |
| **Personality, style, mannerisms** | Any adjectives, a reference clip, a genre | Derive from the character; pick one signature gesture |
| **Audio** | Native voice (default), or an attached voice recording/video for external sync | Native speech, voice described, no music |
| **Medium** | Taken from the sheet or image | Photoreal live-action |

A **video reference of the character** supplies mannerisms and gait (describe them in words; do not copy the setting). An **audio or voice reference** switches to external voice-sync mode. If the user asks for more than 6 s, explain that likeness and lip-sync degrade, and offer several separate 3-6 s sheets (for example one per outfit or per emotional register).

### Step 2: Extract Identity Anchors (Once)

Read the sheet or description and lock only what prevents drift: medium/art style, build and face landmarks, hair silhouette, key garments and materials, footwear, distinctive marks. Write them **once** in one short paragraph; references carry the rest. See [references/style-camera-and-lighting.md](references/style-camera-and-lighting.md) for anchors and medium locks (photoreal, 2D, 3D, painterly). Never force photorealism onto a stylized character.

If the attached image is already a fidicast-format sheet, say the video recreates that layout and keeps its identity, wardrobe and style; if it is a different kind of image, the video builds the layout from it.

### Step 3: Design the Performance Profile and Budget the Clip

Decide what the clip must teach a video generator about this character. One sentence for each:
- **Manner of being**: posture, weight, pace of movement, how they stand when idle.
- **Signature gesture**: one repeatable physical habit (hands, head tilt, shoulder, a prop touch).
- **Voice**: register, texture, pace, accent/language, volume curve.
- **Acting attitude**: how they hold a line (guarded, playful, brittle, commanding), as a tactic aimed at a visible target (Step 3b).

Then put everything on the shared timeline. Open with **frame 1 already in motion** (mid-breath, mid-glance, mid-shift).

| Duration | Beats | Spoken words (English) | Best use |
| :--- | :--- | :--- | :--- |
| **3 s** | 1-2 | 4-8 | Quick quip, signature glance, punchline |
| **4 s** | 2 | 6-11 | One shift with a crisp line |
| **5 s** | 2-3 (baseline, signature moment, settle) | 9-14 | Full voice and personality read |
| **6 s** | 3 | 12-17 | Nuanced line, pause, a prop beat |

For non-English speech, budget about 4-5.5 syllables per second. If the line is too long, tighten it or move to 6 s.

See [references/acting-and-speech-direction.md](references/acting-and-speech-direction.md) for personality-to-motion mapping, face cues, closed-lip `b/p/m` rules and silent performance.

### Step 3b: Call `acting` to Ground the Performance

Load **`acting`** (`acting/SKILL.md`) and run its Ladder before drafting the panel beats so the character never reads glassy or puppeted:
- **Lock the inner engine**: one **motive**, one **personal goal**, one **obstacle** pressing against them, and a **tactic** aimed at a **visible target** (for the left face panel, an off-camera partner's eyes just past the lens—or direct lens contact; for the body panels, a hand, prop, or floor line).
- **Direct the pursuit, never facial muscles**: Do **not** write brow lifts, smirk choreography, trembling lips, or cheek squeezing (`acting` bans surface facial choreography). State what the gaze is checking/testing on its target, paired with natural blinks, breath, weight shifts, and the body's signature gesture—keeping explicit `b/p/m` closed-lip seals and unobstructed-mouth rules solely for speech lip-sync.
- **Keep the container intact**: `acting` supplies the motive, goal, obstacle, tactic, and target-directed eye-work; `characterperformance` keeps ownership of the 3-panel layout, 3–6s word budget, voice/speech direction, signature body gesture across center + back panels, and medium lock. (If `acting` is unavailable, still state one concrete aim, one resistance, and one visible gaze target.)

### Step 4: Assemble the Video-Sheet Prompt

One cohesive English prompt (spoken dialogue verbatim in the user's language, in quotes, no bracketed tags). State each constraint once, positively, in this order:

1. **Format and medium lock**: `A [N]-second video character sheet`, one continuous locked-off shot, horizontal three-panel layout with thin white dividers, seamless neutral gray backdrop, soft even studio light, exact medium of the character. No cuts, no camera movement, nothing crosses a divider.
2. **Identity anchors** (from Step 2, once), plus "the attached character sheet defines face, hair, build and outfit; the video keeps the sheet's three-panel layout".
3. **Left panel, extreme close-up of the face (most prominent)**: timed beats driven by the `acting` tactic — what the gaze checks or tests on its target (off-camera partner's eyes or lens), the inner shift against the obstacle, natural blinks, breath, head angle within about 15 degrees of front, and unobstructed mouth (zero brow/smirk muscle choreography).
4. **Center panel, full body front, head covered by a solid gray circle** matching the backdrop that follows the head; timed body beats: posture, weight shifts, hands, signature gesture, secondary cloth motion; full footwear in frame.
5. **Right panel, full body back**, head visible, mirroring the exact same timed body motion from behind; hair and cloth secondary motion.
6. **Speech, voice and audio**: the line verbatim, spoken by the face in the left panel only, voice description, pace, volume curve, closed-lip seals on named `b/p/m` words; room tone only, **no background music**. External-sync variant: the attached recording is the sole audio source.
7. **Locks**: same character identical in all three panels, exactly one character per panel, panel framing and dividers fixed for the whole clip, frame 1 already in motion, gaze actively engaged on its target with natural blinking and unforced breathing throughout, no on-screen text, labels, captions, subtitles, watermarks.

See [examples/prompt-examples.md](examples/prompt-examples.md) for complete input-to-output pairs.

### Step 5: Validate, Refine, Deliver

```bash
python3 scripts/lint_prompt.py --duration <3-6> --style <photoreal|2d|3d|other> --stdin <<'EOF'
<draft prompt>
EOF
```

Add `--external-audio` for an attached voice track or `--silent` for a non-speaking clip. Fix every error and warning at the root and re-run until it exits `0`.

**Delivery format:**
- A short header: runtime, medium, what to attach (the image character sheet, optional voice file), the generator setting (`16:9`, native audio on), and the character profile you inferred (flag anything invented).
- The prompt in one plain-text code block.
- Remind the user of the intended use: attach the finished 3-6 s clip later as a character reference for performance, style and voice (generator permitting); for identity, still attach the image sheet.
- If the render shows flaws, use [references/troubleshooting-and-adapters.md](references/troubleshooting-and-adapters.md) and patch surgically.

---

## Reference Guides

- [references/acting-and-speech-direction.md](references/acting-and-speech-direction.md): budgets, personality-to-motion grammar, face cues, lip-sync, silent performance.
- [references/style-camera-and-lighting.md](references/style-camera-and-lighting.md): anchor extraction, medium locks, panel framing, flat light, physics and clean frame.
- [references/troubleshooting-and-adapters.md](references/troubleshooting-and-adapters.md): symptom-to-fix table and generator adapters.
- [examples/prompt-examples.md](examples/prompt-examples.md): full video-sheet prompts across mediums.

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): the video character sheet prompt. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
