# Generator Adaptation

Shotwriter's core content layers—proven on Seedance—work universally across AI video generators. Do not research models on the fly for every request: keep the same visible-language layers, run the capability check below, pick the right wrapper, and flag any unconfirmed UI setting in the delivery header.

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
| Reference `@tag` syntax? | Prose roles inside the prompt + `@tag`/attach order in the delivery header |
| Start / end frame? | Start frame only |
| Dedicated negative-prompt field? | None; keep positive locks in the main prompt |
| Duration cap & aspect options? | Read from the UI or ask; never assume. Put both in the delivery header |

## Adapting per capability

- **Video-only (no audio)**: omit `AUDIO` and spoken dialogue; carry every beat visually and add sound in post.
- **Single-shot only (no internal cuts)**: one shot per generation; chain beats via `END STATE` → next start frame (`timing-and-continuity.md`).
- **Tagless or unknown tag syntax**: describe each reference's role in prose; never leave raw `@tags` that the tool might render as text (`assets-and-references.md`).
- **Tight prompt-length ceiling**: trim atmospheric texture and secondary style before trimming cause→effect turns, identity locks, or the `END STATE`.
- **Dedicated negative-prompt field**: supply a short comma-separated noun list (`blurry, distorted anatomy, watermark, on-screen text`) in that field while keeping the main prompt positive.
- **Flowing-prose preference**: use the prose wrapper in `SKILL.md`; keep the same layer order.
- **Image-to-video**: motion-only prompt (`assets-and-references.md`).

## Common wrapper conventions

Treat these as starting defaults; the tool's current UI and the user's experience always win:

| Generator family | Wrapper & syntax convention |
| :--- | :--- |
| **Seedance / Higgsfield** | Default labeled layers; `@Element` / `@Image 1` / `@Video 1` / `@Audio 1` tags with role lines; timed multishots; native audio; positive locks (`seedance-higgsfield.md`) |
| **Kling** | Prose or labeled shots; multi-shot syntax `Shot 1 (0-3s): … Hard cut to. Shot 2 (3-6s): …` with durations summing to total; speech attached to speaker in quotes; confirm native-audio toggle; separate negative-prompt field in API |
| **Veo / Sora / Runway / Luma** | Prose paragraph wrapper following the same layer order; dialogue in quotes with a named speaker (when native audio is on); one primary action and one camera move per shot |
| **Hailuo / MiniMax** | Prose paragraph + bracketed camera commands (`[Push in]`, `[Truck left, Pan right]`, `[Static shot]`, up to three per bracket; avoid invented commands); typically video-only |
| **Wan** | Subject + scene + motion + camera + style; multi-shot `Shot 1 [0-3s]: …`; trailing `Audio:` line; short negative-prompt field |
| **LTX** | One flowing present-tense prose paragraph (avoid labeled lists); quoted speech and physical action cues |

When a generator ignores a named camera move, rewrite the move as its visible frame effect (`"the frame closes smoothly onto her face over the full shot"`).
