# Model Adapters — Syntax, Density Profiles & Quirks

## Contents
- [Adapter Comparison Matrix](#adapter-comparison-matrix)
- [Seedance (2.0 & Multimodal Video Edit)](#seedance-20--multimodal-video-edit)
- [Kling (Omni / 3.0 / Motion Control)](#kling-omni--30--motion-control)
- [Higgsfield Genjutsu](#higgsfield-genjutsu)
- [Wan (2.1 / 2.2 Animate & VACE)](#wan-21--22-animate--vace)
- [MAGI-1 (Sand.ai Autoregressive)](#magi-1-sandai-autoregressive)
- [Gemini Omni Flash / Veo](#gemini-omni-flash--veo)
- [Runway (Gen-4 / Aleph) & Universal Default](#runway-gen-4--aleph--universal-default)
- [Adapting to Any Unlisted AI Video Editor](#adapting-to-any-unlisted-ai-video-editor)

---

## Adapter Comparison Matrix

| Model | Driving Video Syntax | Reference Image Syntax | Default Density | Audio Prompting | Key Hazard |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Seedance 2.0** | `@Video1` | `@Image1`, `@Image2` | Cinematic Prose (150–400w) or Full Spec (700–1,000w) for multi-performer | Supported (native audio) | Untagged or vague `@` mentions cause asset blending |
| **Kling Omni / 3.0** | `@Video1` (native UI) or untagged slot (Motion Control UI) | `@Image1`, `@Image2` (or `<<<image_1>>>` in API wrappers) | Cinematic Prose (150–400w) or Full Spec (600–1,000w) | Supported on audio-enabled tiers | Referencing an unattached tag triggers errors or dropped conditioning |
| **Higgsfield Genjutsu** | Untagged: `"the attached motion transfer video"` | `<<<image_1>>>`, `<<<image_2>>>` (in attach order) | Full Director Spec (850–1,250w) | Supported (strict diegetic/script locks) | Using `@` tags or tagging the driving video breaks routing |
| **Wan 2.1 / 2.2 (Animate / VACE)** | Dedicated driving-video slot (do not tag) | Dedicated reference-image slot (do not tag) | Compact Visual-Only (60–140w) | **Forbidden** (visual-only encoder) | Long prompts or re-describing motion causes jitter/morphing |
| **MAGI-1 (Sand.ai)** | Causal prefix/video chunk conditioning | Anchor first/key frame | Chunked Timeline (40–80w per 1–3s chunk) | **Forbidden** (visual-only) | Abrupt semantic jumps across 24-frame chunks cause warping |
| **Gemini Omni Flash / Veo** | Natural reference (`the source video` / attached clip) | Natural reference (`the reference image` / visual handle) | Cinematic Prose (150–400w) | Supported (native diegetic & speech) | Tag-salad / ALL-CAPS boilerplate degrades natural reasoning |
| **Runway Gen-4 / Aleph** | Source video input (`the source video`) | Reference image(s) (`the reference image`) | Cinematic Prose (120–300w) | Optional / silent-first | Over-specifying unchanged scene details triggers full regeneration |
| **Universal Default** | `[Video 1]` (driving video) | `[Image 1]`, `[Image 2]` (in attach order) | Cinematic Prose (200–450w) | Included (marked optional if silent model) | Keep role bindings explicit so user can map tags in one edit |

---

## Seedance (2.0 & Multimodal Video Edit)

- **Tag Syntax**: Explicitly mention `@Video1` for the driving video and `@Image1`, `@Image2`, ... for characters, replacement objects, or locations. Never drop a bare tag without immediately stating its exact contribution.
- **Binding Pattern**: Anchor identity/replacement first, then bind kinetic transfer or surgical swap scope:
  - *Forms 1–3*: `Use @Image1 for the [visual handle]'s exact appearance, hair, and wardrobe. Transfer the exact body movement, timing, and choreography from @Video1...`
  - *Form 4 Swap*: `Edit @Video1 to replace [exact original target] with the [object/subject] from @Image1. Preserve every other element of @Video1 unchanged...`
- **Density**: Use **Cinematic Prose (180–400 words)** for single-subject motion transfers and Form 4 swaps. Escalate to **Full Director Spec (700–1,000 words)** only for complex multi-performer choreography with rebuilt Form 3 cameras.
- **Audio & Mouths**: Supports synchronized native audio; always state the Mouth Lock and diegetic audio boundary clearly.

---

## Kling (Omni / 3.0 / Motion Control)

- **Two Operating Modes**:
  1. **Kling Omni / Multi-Element Video Edit**: Uses `@Video1` and `@Image1`, `@Image2` sequentially in the prompt (note: some third-party pipeline wrappers translate tags to `<<<image_1>>>`; ask or match whichever syntax the user's interface uses).
  2. **Kling Motion Control (Dedicated Slots)**: The driving video and character image occupy separate UI slots—refer to them naturally as `"the reference motion video"` and `"the character from the reference image"`, keeping the prompt concise (100–250 words).
- **Rules**:
  - Never reference an `@ImageN` or `@VideoN` index that is not uploaded.
  - Focus prompt tokens on **what changes** (new world, lighting, surface physics, or the swapped target's integration) rather than re-describing static facial anatomy already present in `@Image1`.
  - For Form 4 swaps, state explicitly that camera motion, framing, background, and untouched subjects from `@Video1` remain locked.

---

## Higgsfield Genjutsu

- **Tag Syntax (Strict Low Freedom)**:
  - The driving video is added in a dedicated motion-transfer slot and is **never tagged**. Always call it `"the attached motion transfer video"`.
  - Every other reference (characters, replacement objects, locations, props) is tagged `<<<image_1>>>`, `<<<image_2>>>`, numbered strictly in **attachment order**, never narrative order. Never use `@` tags.
- **Density**: **Full Director Spec (850–1,250 words)** using the exact ordered block labels from the prompt-blocks guide.
- **Mandatory Rules**:
  - Open the Intro Paragraph with continuous-shot runtime, explicit control boundary, and verbatim `HARD LOCK` mouth sentence.
  - Maximum **four** `CRITICAL` blocks (plus `NO ON-SCREEN TEXT — CRITICAL`).
  - No separate negative-prompt block; keep exclusions inline within each section.
  - Always include the full diegetic audio suppression tail when audio is non-musical so Genjutsu does not hallucinate background beats.

---

## Wan (2.1 / 2.2 Animate & VACE)

Wan Animate and Wan VACE rely on direct spatiotemporal/latent conditioning from the driving video and reference image. Long, verbose, or audio-heavy prompts actively fight this conditioning.

- **Tag Syntax**: None—assets are wired into dedicated slots or ComfyUI/VACE nodes. Refer to subjects cleanly by visual handle.
- **Density**: **Compact Visual-Only (60–140 words)**. Exceeding ~150 words dilutes text-encoder attention and causes temporal flicker.
- **Strict Constraints**:
  - **Do not describe core body choreography** already supplied by the driving video (writing *"she spins, raises her left arm, and jumps"* clashes with latent pose tracks and causes limb warping).
  - **Strip all facial anatomy descriptions** if a character reference image is supplied—describe wardrobe material/physics, environment, lighting, and cinematography only.
  - **Zero audio/mood words**: Never write `"silent"`, `"no music"`, `"diegetic audio"`, `"dialogue"`, or `"heavy breathing"`. Wan is a visual-only encoder.
  - **Add subtle ambient world motion** (wind in hair/foliage, drifting dust, rippling reflections) so the transferred subject feels embedded rather than pasted onto a frozen backdrop.
- **Form 4 Swap (Wan VACE)**: Specify the exact material, color, lighting wrap, shadow contact, and preservation of surrounding background in 60–110 crisp visual words.

---

## MAGI-1 (Sand.ai Autoregressive)

MAGI-1 generates and edits video sequentially in **24-frame (~1 second at 24fps) causal chunks**, where each chunk denoises conditioned on the preceding frames.

- **Tag Syntax**: None—visual conditioning is anchored via start frames, keyframe anchors, or prior video chunks on the timeline canvas.
- **Density**: **Chunked Timeline (40–80 words per chunk)** segmented by timestamps (`[0-2s]`, `[2-4s]`, `[4-6s]`).
- **Strict Constraints**:
  - Write **causal momentum cues** across chunk boundaries (`"continuing forward stride"`, `"maintaining angular momentum from the prior second"`).
  - Avoid abrupt semantic jumps between adjacent chunks (suddenly spawning new lighting or objects causes causal tearing).
  - Separate **camera vector** from **subject action** clearly in each chunk.
  - **Zero audio words**: Visual rendering cues only.

---

## Gemini Omni Flash / Veo

Gemini Omni Flash reads text, multiple reference images, and the driving video in a unified multimodal pass and supports multi-turn conversational editing.

- **Tag Syntax**: Natural language references (`the source video`, `the character from the first reference image`, `the product in the reference photo`) paired with clear visual handles. Avoid brittle markup like `<<<image_1>>>` unless the user's API wrapper requires it.
- **Density**: **Cinematic Prose (150–400 words)** in clean, direct paragraphs. Avoid ALL-CAPS tag-salad walls (`8K, photorealism, HDR, trending...`) which reduce instruction adherence compared to clear directorial prose.
- **Multi-Turn Workflow**: On first pass, establish form, isolation/preservation locks, mouth lock, lighting integration, and audio. On follow-up iterations, issue targeted conversational deltas (*"Keep the exact motion and swap integration, but cool the rim light to match the blue hallway and tighten finger occlusion over the label"*).
- **Audio & Mouths**: Native audio and lip-sync are strong; explicitly state closed-mouth or exact-script locks plus diegetic sound design.

---

## Runway (Gen-4 / Aleph) & Universal Default

### Runway Gen-4 / Aleph (Video-to-Video Editing)
- **Syntax**: Natural language referring to `"the source video"` and `"the reference image"`.
- **Density**: **Cinematic Prose (120–300 words)**.
- **Form 4 Swap Strength**: Excels at surgical in-video object/subject swaps and lighting relighting when the prompt stays concise and explicitly forbids altering camera trajectory, background geometry, or non-target elements. Avoid over-describing untouched parts of the frame.

### Universal Default (When Target Model Is Unspecified)
- **Syntax**: Numbered explicit bracket tokens `[Video 1]` (driving video) and `[Image 1]`, `[Image 2]` (in attach order), paired with a 1-line asset manifest above the prompt so the user can paste directly or swap `[Image 1]` → `@Image1` / `<<<image_1>>>` trivially.
- **Density**: **Cinematic Prose (200–450 words)** preserving all core locks (control boundary, role/target binding, mouth lock, physics/occlusion, lighting integration, audio boundary).

---

## Adapting to Any Unlisted AI Video Editor

When a user brings a newer or unlisted AI video editor, classify it along three axes before drafting:

1. **Conditioning Mechanism**:
   - *Inline multimodal prompt tags* (`@Asset`, `<<<asset>>>`) → Bind every tag explicitly with its single responsibility.
   - *Dedicated UI slots* (Driving Video slot + Reference Image slot) → Omit raw tags; refer cleanly by visual handle and avoid re-describing slot-owned features.
   - *Autoregressive / timeline chunks* → Segment prompts by timestamp with smooth momentum continuity.
2. **Text Capacity**:
   - *Long-context multimodal LLM* → 200–450w prose (up to 1,100w for complex multi-performer director specs).
   - *Short diffusion text encoder (CLIP/T5-style)* → 60–140w visual-only descriptors.
3. **Audio Generation**:
   - *Native audio output* → Always include Mouth Lock + diegetic/script/silent audio specification.
   - *Silent video output* → Omit all audio/music/dialogue cues so visual tokens aren't wasted.
