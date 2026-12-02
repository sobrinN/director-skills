#!/usr/bin/env python3
"""
lint_prompt.py - Deterministic validator for 3-6 second character performance video prompts.

Checks:
1. Runtime is strictly within 3-6 seconds and stated in the prompt.
2. Spoken dialogue word count fits conversational pacing for the target duration.
3. Unresolved template placeholders ([brackets], TODO, TBD) are absent.
4. Video-sheet layout lock is present (three panels, gray backdrop, extreme close-up face, gray circle, back view, locked-off camera).
5. Clean-frame / no-on-screen-text guardrail is present for speaking clips.
6. Audio direction (native delivery or external sync) and music suppression are clear.
7. Medium consistency (warns if photoreal jargon appears in stylized/2D/3D prompts).
8. Basic performance craft checks (temporal beats, acting gaze/body cues, zero facial-muscle puppetry).
"""

import argparse
import re
import sys
from pathlib import Path

# Dependencies: Python 3.8+ Standard Library only.

# Supported runtime window defined by the characterperformance skill contract.
MIN_DURATION_SEC = 3
MAX_DURATION_SEC = 6

# Natural intelligible English speech averages ~2.2-2.8 words/sec;
# exceeding ~2.9 words/sec in a 3-6s clip reliably causes rushed/mushy lip-sync or clipped endings.
MAX_WORDS_PER_SEC = 2.9

# Prompt length heuristic: under ~70 words usually omits critical locks (lighting, camera, acting);
# over ~450 words dilutes video-generator attention across competing directives.
MIN_RECOMMENDED_WORDS = 150
MAX_RECOMMENDED_WORDS = 450

RE_QUOTED = re.compile(r'"([^"]+)"')
RE_BRACKET_PLACEHOLDER = re.compile(r"\[[A-Za-z0-9_ ,./:-]{2,60}\]")
RE_TODO = re.compile(r"\b(TODO|TBD|FIXME|INSERT HERE)\b", re.IGNORECASE)
RE_DURATION_MENTION = re.compile(r"\b([1-9][0-9]?)\s*(?:-|\s)?(?:second|seconds|sec|s)\b", re.IGNORECASE)


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text))


def lint_prompt(
    text: str,
    duration: int,
    style: str = "photoreal",
    external_audio: bool = False,
    silent: bool = False,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    stripped = text.strip()
    if not stripped:
        errors.append("Prompt is empty. Provide a complete video prompt via file path or --stdin.")
        return errors, warnings

    lower = stripped.lower()

    # 1. Duration bounds check
    if not (MIN_DURATION_SEC <= duration <= MAX_DURATION_SEC):
        errors.append(
            f"Target duration {duration}s is outside the supported {MIN_DURATION_SEC}-{MAX_DURATION_SEC}s range. "
            f"Split longer performances into multiple {MIN_DURATION_SEC}-{MAX_DURATION_SEC}s shots."
        )

    # Verify duration is explicitly stated in the prompt
    duration_mentions = [int(m.group(1)) for m in RE_DURATION_MENTION.finditer(stripped)]
    if duration not in duration_mentions:
        warnings.append(
            f"Prompt does not explicitly mention '{duration}-second' or '{duration} seconds'. "
            "State the exact runtime near the start so the generator paces motion accurately."
        )

    # 2. Unresolved placeholders / stage tags
    placeholders = RE_BRACKET_PLACEHOLDER.findall(stripped)
    if placeholders:
        errors.append(
            f"Found bracketed placeholders or stage tags: {placeholders[:5]}. "
            "Fill all template brackets and move delivery cues outside quoted dialogue as prose."
        )
    if RE_TODO.search(stripped):
        errors.append("Found unresolved TODO/TBD/FIXME marker in prompt. Replace with concrete direction.")

    # 3. Video-sheet layout lock (three-panel fidicast format)
    layout_checks = [
        ("three-panel", ["three-panel", "three panel", "3-panel"], "state the horizontal three-panel layout"),
        ("gray backdrop", ["neutral gray", "neutral grey"], "state the seamless neutral gray backdrop"),
        ("extreme close-up face panel", ["extreme close-up"], "left panel must be an extreme close-up of the face"),
        ("gray circle over the head", ["circle"], "front body panel needs a solid gray circle covering the head"),
        ("back view", ["from behind", "back view", "full body back", "rear view"], "right panel must show the full body from the back"),
        ("locked-off camera", ["locked-off", "locked off"], "state one continuous locked-off shot, no cuts, no camera movement"),
    ]
    for label, terms, hint in layout_checks:
        if not any(t in lower for t in terms):
            errors.append(f"Missing layout element ({label}): {hint}.")
    for term in ["push-in", "push in", "dolly", "whip pan", "zoom in", "handheld", "orbit"]:
        if re.search(rf"(?<!no )(?<!without )\b{term}\b", lower):
            errors.append(f"Camera movement term '{term}' found: the video sheet is a locked-off shot.")
    if not any(t in lower for t in ["character sheet", "reference sheet", "attached sheet", "reference image", "@image"]):
        warnings.append("Prompt does not reference the attached character sheet/image. Anchor identity to it, or describe the character once.")
    if "exactly one character per panel" not in lower and "one character per panel" not in lower:
        warnings.append("Add 'exactly one character per panel' to prevent duplicate figures.")

    # 4. Dialogue pacing & clean-frame checks
    quoted_segments = [q.strip() for q in RE_QUOTED.findall(stripped) if q.strip()]
    if silent:
        if quoted_segments:
            warnings.append(
                f"Silent mode selected, but quoted text was found ({quoted_segments[:2]}). "
                "Remove spoken lines or omit --silent."
            )
        if not any(k in lower for k in ["no talking", "no speech", "mouth closed", "mouth stays closed", "silent", "no lip movement"]):
            warnings.append(
                "Silent clip should explicitly note relaxed/closed mouth with no talking to prevent hallucinated lip flapping."
            )
    else:
        if not quoted_segments and not external_audio:
            errors.append(
                "No quoted spoken dialogue found (and --silent not set). Include the verbatim spoken line in double quotes."
            )
        elif quoted_segments:
            # Estimate spoken dialogue length from the primary quoted line(s)
            # Deduplicate identical quotes if the prompt repeats the full line in the Speech block
            unique_quotes = list(dict.fromkeys(quoted_segments))
            # Prefer the longest single quote if it contains the smaller beat quotes
            longest_quote = max(unique_quotes, key=len)
            sub_quotes_contained = all(
                (q == longest_quote or q.rstrip(".,!?—-") in longest_quote)
                for q in unique_quotes
            )
            spoken_text = longest_quote if sub_quotes_contained else " ".join(unique_quotes)
            spoken_words = count_words(spoken_text)
            max_allowed = int(round(duration * MAX_WORDS_PER_SEC))

            if spoken_words > max_allowed:
                errors.append(
                    f"Spoken dialogue is ~{spoken_words} words, exceeding the ~{max_allowed}-word budget for a "
                    f"{duration}s clip ({MAX_WORDS_PER_SEC} words/sec max). Trim the line or extend duration up to 6s."
                )

        # Clean-frame / no-captions check (critical when dialogue is present)
        if not any(k in lower for k in ["no on-screen text", "no captions", "no subtitles", "clean frame"]):
            errors.append(
                "Missing clean-frame guardrail. Speaking prompts must explicitly forbid on-screen text, captions, and subtitles."
            )

        # Mouth readability check
        if not any(k in lower for k in ["unobstructed", "lip", "mouth", "jaw", "syllable"]):
            warnings.append(
                "Prompt lacks explicit mouth/lip articulation or obstruction cues. Add closed-lip (b/p/m) and unobstructed-mouth direction."
            )

    # 5. Audio mode consistency
    if external_audio:
        if not any(k in lower for k in ["sole", "attached", "recording", "voice reference", "@video"]):
            errors.append(
                "External audio mode enabled, but prompt does not bind lip-sync to the attached audio/video recording."
            )
        if not any(k in lower for k in ["no additional audio", "no music", "no extra"]):
            warnings.append(
                "External audio mode should forbid generated music, foley, or extra dialogue so the attached track stays clean."
            )
    else:
        if not silent and not any(k in lower for k in ["voice", "alto", "baritone", "tenor", "soprano", "tone", "pace", "whisper", "murmur"]):
            warnings.append(
                "Native speech prompt lacks vocal delivery cues (register, texture, pace, or volume curve)."
            )
        if not any(k in lower for k in ["no background music", "no music", "no soundtrack", "score", "music"]):
            warnings.append(
                "Specify 'no background music' (or explicit music intent) so the generator does not add an unwanted soundtrack."
            )

    # 6. Acting, framing, lighting & first-frame checks
    if not any(k in lower for k in ["frame 1", "first frame", "already in motion", "mid-breath", "mid-inhale", "mid-exhale", "mid-turn", "mid-squint"]):
        warnings.append(
            "Prompt does not specify an already-in-motion Frame 1. Start mid-breath or mid-movement to avoid a stiff opening."
        )

    performance_cues = ["gaze", "eye", "eyes", "blink", "breath", "breathing", "inhale", "exhale", "shoulder", "shoulders", "weight", "posture", "hand", "hands", "chin", "head", "nod", "tilt", "listener", "check", "test"]
    matched_cues = sum(1 for cue in performance_cues if re.search(rf"\b{re.escape(cue)}\b", lower))
    if matched_cues < 3:
        warnings.append(
            f"Only {matched_cues} grounded acting/body cue(s) detected. Anchor the performance with target-directed gaze checks, breath, posture, and hand/body channels from `acting`."
        )

    facial_choreo_re = re.compile(
        r"\b(?:brows?\s+(?:lift|lifts|shoot|knit|lower|lowering|furrow)|eyebrows?\s+(?:lift|raise|cock|cocked)|eyes?\s+widen|lips?\s+quiver|mouth\s+trembles?|tears?\s+well|smirk|mouth\s+corner)\b",
        re.IGNORECASE,
    )
    choreo_hits = facial_choreo_re.findall(stripped)
    if choreo_hits:
        warnings.append(
            f"Facial-muscle choreography detected ({sorted(set(choreo_hits))[:4]}). Replace surface muscle commands with a target-directed acting tactic, gaze check, breath, and physical channel (per `acting`)."
        )

    if not any(k in lower for k in ["light", "key", "shadow", "relight", "rim", "sunlight", "window"]):
        warnings.append("Prompt lacks lighting direction (soft even studio light on the gray backdrop).")

    # 7. Style cross-contamination checks (ignore explicit negations like "no photorealism")
    if style in {"2d", "3d"}:
        photoreal_terms = ["photorealism", "photorealistic", "skin pores", "vellus hair", "180-degree shutter"]
        photoreal_leak = []
        for term in photoreal_terms:
            pattern = re.compile(
                rf"(?<!no )(?<!not )(?<!never )(?<!avoid )(?<!without )\b{re.escape(term)}\b"
            )
            if pattern.search(lower):
                photoreal_leak.append(term)
        if photoreal_leak:
            errors.append(
                f"Style mismatch for '{style}' sheet: found live-action photorealism terms {photoreal_leak}. "
                "Replace with medium-faithful style vocabulary from references/style-camera-and-lighting.md."
            )

    # 8. Total prompt length balance
    total_words = count_words(stripped)
    if total_words < MIN_RECOMMENDED_WORDS:
        warnings.append(
            f"Prompt is short ({total_words} words; recommended {MIN_RECOMMENDED_WORDS}-{MAX_RECOMMENDED_WORDS}). "
            "Verify that visual anchors, beats, audio, and lighting are all covered."
        )
    elif total_words > MAX_RECOMMENDED_WORDS:
        warnings.append(
            f"Prompt is long ({total_words} words; recommended <= {MAX_RECOMMENDED_WORDS}). "
            "Trim repetitive phrasing so core acting and speech cues keep priority."
        )

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Lint a 3-6 second character performance video prompt for pacing, locks, and craft."
    )
    parser.add_argument("prompt_file", nargs="?", help="Path to text file containing the prompt (or use --stdin)")
    parser.add_argument("--stdin", action="store_true", help="Read prompt text from standard input")
    parser.add_argument("--duration", type=int, required=True, help="Target clip duration in whole seconds (3-6)")
    parser.add_argument(
        "--style",
        choices=["photoreal", "2d", "3d", "other"],
        default="photoreal",
        help="Visual medium matching the character sheet (default: photoreal)",
    )
    parser.add_argument("--external-audio", action="store_true", help="Prompt syncs to an attached voice track")
    parser.add_argument("--silent", action="store_true", help="Non-speaking character performance clip")

    args = parser.parse_args()

    if args.stdin:
        text = sys.stdin.read()
    elif args.prompt_file:
        path = Path(args.prompt_file)
        if not path.is_file():
            print(f"ERROR: File not found: {path}", file=sys.stderr)
            sys.exit(1)
        text = path.read_text(encoding="utf-8")
    else:
        parser.error("Provide either a prompt_file path or --stdin.")

    errors, warnings = lint_prompt(
        text=text,
        duration=args.duration,
        style=args.style,
        external_audio=args.external_audio,
        silent=args.silent,
    )

    for w in warnings:
        print(f"WARN : {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
