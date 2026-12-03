# Generator Adaptation

Shotwriter's canonical 8-section labeled format (`GENERAL STYLE:`, `CHARACTERS:`, `ENVIRONMENT:`, `VISUAL LOOK:`, `SHOT n:` + `PERFORMANCE:`, `LOCKS:`, `SOUND:`) is used across all AI video generators. Do not research models on the fly and do not flatten prompts into a different schema unless the user explicitly asks: keep the same 8-section structure, run the capability check below, adapt only internal syntax where needed, and flag any unconfirmed UI setting in the delivery header.

## Contents
- [Capability check](#capability-check)
- [Adapting per capability](#adapting-per-capability)
- [Common wrapper conventions](#common-wrapper-conventions)

---

## Capability check

Confirm these six switches from the user or the tool's UI, falling back to the safe default when unknown:

| Capability | Default when unknown |
| :--- | :--- |
| Native audio & dialogue? | Include audio when the generator supports native audio and the scene calls for sound; omit for video-only tools or silent clips. When unsure, omit or flag the audio toggle in the header |
| Multi-shot / timecodes in one clip? | Single continuous shot (or un-timed `SHOT 1 … HARD CUT … SHOT 2`) |
| Reference `@tag` syntax? | Prose roles inside `CHARACTERS:` / `ENVIRONMENT:` + `@tag`/attach order in the delivery header |
| Start / end frame? | Start frame only |
| Dedicated negative-prompt field? | None; keep positive locks in the main prompt |
| Duration cap & aspect options? | Read from the UI or ask; never assume. Put both in the delivery header |

## Adapting per capability

- **Video-only (no audio)**: omit `SOUND:` and spoken dialogue; carry every beat visually and add sound in post.
- **Single-shot only (no internal cuts)**: `SHOT 1:` + `PERFORMANCE:` only; chain beats across generations via `END STATE:` → next generation's `SHOT 1:` (`timing-and-continuity.md`).
- **Tagless or unknown tag syntax**: describe each reference's role in prose inside `CHARACTERS:` / `ENVIRONMENT:`; never leave raw `@tags` that the tool might render as text (`assets-and-references.md`).
- **Tight prompt-length ceiling**: keep all 8 section headings concise; trim secondary atmospheric texture before trimming cause→effect turns, identity locks, or `END STATE:`.
- **Dedicated negative-prompt field**: supply a short comma-separated noun list (`blurry, distorted anatomy, watermark, on-screen text`) in that field while keeping `LOCKS:` positive.
- **Image-to-video**: keep the 8 sections with concise `@Image 1` anchors in `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:`, and motion/camera/action inside `SHOT 1:` (`assets-and-references.md`).

## Common internal syntax conventions

Treat these as starting defaults inside the canonical 8-section structure; the tool's current UI and the user's experience always win:

| Generator family | Internal syntax conventions inside the 8 sections |
| :--- | :--- |
| **Seedance / Higgsfield** | `@Element` / `@Image 1` / `@Video 1` / `@Audio 1` tags declared in `CHARACTERS:` / `ENVIRONMENT:`; timed `SHOT n: (0.0–X.Xs)` cuts; native audio in `SOUND:`; `LOCKS:` (`seedance-higgsfield.md`) |
| **Kling** | Multi-shot timestamps inside `SHOT 1: (0-3s)` / `SHOT 2: (3-6s, HARD CUT)` summing to total; speech attached to speaker in quotes in `SOUND:`; confirm native-audio toggle; separate negative-prompt field in API |
| **Veo / Sora / Runway / Luma** | Present-tense clarity inside each labeled section; dialogue in quotes with a named speaker in `SOUND:` (when native audio is on); one primary action and one camera move per `SHOT n:` |
| **Hailuo / MiniMax** | Keep the 8 labeled sections and place bracketed camera commands (`[Push in]`, `[Truck left, Pan right]`, `[Static shot]`, up to three per bracket; avoid invented commands) inside `SHOT n:`; omit `SOUND:` if video-only |
| **Wan** | Multi-shot timestamps `SHOT 1: (0-3s)` / `SHOT 2: (3-6s)` inside the standard structure; omit `SOUND:` if video-only; short negative-prompt field |
| **LTX** | Concise present-tense action inside each labeled section; quoted speech in `SOUND:` and concrete physical action cues in `SHOT n:` |

When a generator ignores a named camera move, rewrite the move as its visible frame effect (`"the frame closes smoothly onto her face over the full shot"`).
