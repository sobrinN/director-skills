# Director Skills

A modular pack of **9 AI agent skills** for writing production-grade prompts, stories/scripts, character sheets, performance reference clips, fight choreography, optical lens direction, and video-edit instructions across AI image and video generators.

Designed for AI agents following the `SKILL.md` + `AGENTS.md` convention (Codex, Claude Code, Antigravity, Cursor, and compatible agent harnesses), with deterministic Python validation scripts included.

---

## Architecture Overview

The pack is organized around **1 master orchestrator**, **4 dual-mode companions**, and **4 standalone specialists** (see [AGENTS.md](AGENTS.md) for the full routing and conflict-resolution contract):

```text
[No story yet]
   storybuilder ──(uses sequencing in Stages 4–5)──▶ Pure Production Script (TITLE: .. FADE OUT.)
        ├──▶ fidicast (3-panel image character sheet)
        │         └──▶ characterperformance (3–6s video character sheet, calls acting)
        └──▶ shotwriter (MASTER video-prompt orchestrator)
                  ├── sequencing   (Goal → Obstacle → Tactic → Reversal → Value Shift)
                  ├── acting       (ACTING TASK blocks, target-directed eye-work)
                  ├── anamorphic   (FOV°, T-stop falloff, oval bokeh, streak flares, grain)
                  └── fighting     (JKD, Wing Chun, Boxing, MMA, Sword + FIGHT STYLE LOCK)

[Existing video edit]
   videoedit ──(standalone)──▶ Forms 1–3 (motion/camera transfer) or Form 4 (subject/object swap)
```

---

## Included Skills (9)

### Master Orchestrator
| Skill | Role | Details |
| :--- | :--- | :--- |
| **[shotwriter](shotwriter/SKILL.md)** | **Master AI video prompt writer** | Entry point for any video scene prompt (text-to-video, image-to-video, reference-to-video, extend/continue). Owns layer order, blocking, first frame, camera movement, FOV steps, Kelvin lighting, physics, audio, timing/cuts, `@tags`, positive locks, generator wrappers, and linting. Automatically composes `sequencing`, `acting`, `anamorphic`, and `fighting` per [companion-skills.md](shotwriter/references/companion-skills.md). |

### Dual-Mode Companions (Called by `shotwriter`, Also Runnable Standalone)
| Skill | When Composed by `shotwriter` | When Run Standalone |
| :--- | :--- | :--- |
| **[sequencing](sequencing/SKILL.md)** | Multi-beat scenes, story moments, flat/vague ideas, prompt chains (`Goal → Obstacle → Tactic → Reversal → Value Shift`). Also used internally by `storybuilder`. | Auditing pasted prompt chains, storyboards, or scripts (`AUDIT`), mapping dramatic beat structure, or writing screenplay beats. |
| **[acting](acting/SKILL.md)** | Any visible character (including silent listeners) needing grounded subtext, eye-work, or dialogue delivery via `ACTING TASK` blocks. Also called by `characterperformance`. | Fixing stiff/robotic/dead acting in existing prompts, or writing standalone `ACTING TASK` blocks. |
| **[anamorphic](anamorphic/SKILL.md)** | Cinematic/anamorphic lens look slotted into `OPTICS` and `STYLE` (FOV°, aperture falloff, vertical oval bokeh, streak flares, focus anchor, film grain). | **Cinematic still-image prompts** (`2.39:1` location plates and film-still portraits), T-stop/lens advice, and standalone optical snippets. |
| **[fighting](fighting/SKILL.md)** | Combat scenes: Jeet Kune Do (default), Wing Chun, Boxing, MMA, or Sword beats translated into pure body geometry plus closing `FIGHT STYLE LOCK`. | Standalone fight choreography beat breakdowns, move lookups, or combat mechanics repair. |

### Standalone Specialists
| Skill | Purpose | Output & Handoff |
| :--- | :--- | :--- |
| **[storybuilder](storybuilder/SKILL.md)** | Stage 0 story development from zero or a rough idea via a structured stage-by-stage interview. | Pure generator-agnostic Production Script (`TITLE:` to `FADE OUT.`), then hands off to `shotwriter` (or `fidicast` / `characterperformance` first). |
| **[fidicast](fidicast/SKILL.md)** | Image character sheets, turnarounds, face locks, and outfit/hair swaps in a single-face 3-panel layout (left portrait, center front body with gray circle over head, right back body). | Copy-paste **image prompt** (`16:9` tool setting). Finished sheets serve as `@Image` references in `shotwriter` or input to `characterperformance`. |
| **[characterperformance](characterperformance/SKILL.md)** | 3–6s **video character sheets** in the `fidicast` 3-panel layout capturing voice, mannerisms, signature gesture, acting (`acting` Step 3b), and medium style. | Copy-paste **video prompt** (supports native speech, external audio sync, or `--silent` mode). Finished clips act as performance/voice/style references in `shotwriter`. |
| **[videoedit](videoedit/SKILL.md)** | Strictly for editing an existing video: **Forms 1–3** (Body Copy, Camera Copy, Body Copy + New Camera) and **Form 4** (Subject / Object Swap with Scene & Mouth Locks). | Model-adapted **video-edit prompt** isolated from `shotwriter` and its companions. |

> **Scope note on still images:** For still image generation, this pack specifically covers **character sheets / turnarounds / outfit swaps** (`fidicast`) and **anamorphic `2.39:1` cinematic stills & location plates** (`anamorphic`). It does not include a separate generic spherical/illustration still-image skill.

---

## Supported Generators & Formats

Prompt structures and wrappers adapt cleanly across major AI image and video generators:

- **Video Generation (`shotwriter`):** Seedance, MAGI-2, Veo, Kling, Sora, Runway, Hailuo / MiniMax (bracketed camera syntax), Wan, LTX, Luma, Higgsfield (including Elements & 30s timelines), plus a **Universal Labeled** or **Prose Paragraph** fallback. See [generator-adaptation.md](shotwriter/references/generator-adaptation.md).
- **Video Editing (`videoedit`):** Seedance 2.0, Kling (Omni / 3.0 / Motion Control), Higgsfield Genjutsu, Wan (2.1 / 2.2 Animate & VACE), MAGI-1, Gemini Omni Flash / Veo, Runway (Gen-4 / Aleph), plus a **Universal Default** adapter. See [model-adapters.md](videoedit/references/model-adapters.md).
- **Image Generation (`fidicast` & `anamorphic`):** Natural-language and tag/slot-based image models supporting `16:9` character sheets (`<<<image_1>>>`, `@image1`, or plain prose) and `2.39:1` / `21:9` cinematic plates.

---

## Quick Start & Installation

### Option 1: Open the Repository Directly
Clone the repository and open it in any `AGENTS.md`-aware AI agent workspace:

```bash
git clone https://github.com/sobrinN/director-skills.git
cd director-skills
```

Your agent will read [AGENTS.md](AGENTS.md) automatically and route requests across the 9 skills.

### Option 2: Install into Your Global Agent Skills Directory
Copy the 9 skill folders (and optionally keep `AGENTS.md` as your workspace or user operating rules) into your agent's skills directory—for example:

```bash
# Generic ~/.agents/skills (or adjust to ~/.claude/skills, ~/.gemini/skills, etc.)
mkdir -p ~/.agents/skills
cp -R acting anamorphic characterperformance fidicast fighting sequencing shotwriter storybuilder videoedit ~/.agents/skills/
```

---

## Built-in Deterministic Linters

Four skills bundle **Python 3.8+ standard-library-only** linters (`stdin`-friendly so no temporary prompt files need to be saved):

```bash
# 1. Shotwriter video prompt linter
python3 shotwriter/scripts/lint_prompt.py - --duration 8 [--max-words 250] < prompt.txt

# 2. CharacterPerformance 3–6s video-sheet linter
python3 characterperformance/scripts/lint_prompt.py --duration 5 --style photoreal --stdin < prompt.txt
# (Also supports: --style 2d|3d|other, --external-audio, --silent)

# 3. VideoEdit prompt validator
python3 videoedit/scripts/validate_prompt.py --model universal --form 4 --mouth preserve - < prompt.txt
# (Models: gemini|genjutsu|kling|magi|runway|seedance|universal|wan; Forms: 1|2|3|4; Mouth: closed|exact|match|preserve)

# 4. StoryBuilder production script linter (pure TITLE: .. FADE OUT. text)
python3 storybuilder/scripts/lint_script.py --stdin < script.txt
```

---

## Core Craft Principles

1. **Write the visible & measurable:** Replace vague abstractions (`"tense"`, `"fast"`, `"light fog"`) with observable action, speeds (`km/h`), atmosphere density (`%` or meters), `Kelvin` color temperature, and `FOV°` steps.
2. **Mental pursuit over facial puppetry:** Never write emotion labels (`"sadly"`) or brow/smirk micromanagement; direct `MOTIVE`, `GOAL`, `OBSTACLE`, and `TACTIC` aimed at a concrete visual target.
3. **Positive phrasing:** State the target physical state (`"stays upright, feet planted"`) rather than negation walls that cause generators to render forbidden tokens.
4. **No jargon leakage:** Keep martial-arts terminology out of fight prompt bodies (`fighting`), keep lens/camera/brand names out of scripts (`storybuilder`), and keep each generation sealed with no `"as before"` references (`END STATE` → `FIRST FRAME`).

---

## License

[MIT](LICENSE)
