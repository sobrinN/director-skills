#!/usr/bin/env python3
"""
validate_prompt.py - Deterministic linter for VideoEdit motion-transfer and
subject/object swap prompts.

Checks:
1. Model-specific asset tag syntax (@Video1/@Image1, <<<image_N>>>, slot-only).
2. Model-appropriate word budget (prevents Wan/MAGI bloat or Genjutsu under-spec).
3. Audio leakage into visual-only models (Wan, MAGI).
4. Mouth-lock consistency (closed-mouth contradictions, leaked lyrics/song names).
5. Form 4 Swap requirements (scene preservation, occlusion, optical integration).
6. Universal prompt hygiene (no tool names, no aspect ratios, no separate
   negative-prompt section header).

Dependencies: Python 3.8+ Standard Library only.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# Word-count ranges reflect text-encoder attention & instruction-following sweet spots:
# - Compact visual encoders (Wan) degrade above ~150 words due to token dilution.
# - Autoregressive chunked prompts (MAGI) stay concise per 1-3s chunk to prevent drift.
# - Multimodal LLM prose models (Gemini, Seedance, Kling, Runway, Universal) balance
#   constraint density with readability at 120-550 words (wider when multi-performer).
# - Full director specs (Genjutsu) use explicit multi-block isolation at 650-1,400 words.
MODEL_PROFILES: Dict[str, Dict] = {
    "genjutsu": {
        "min_words": 500,
        "max_words": 1450,
        "allow_audio": True,
        "forbid_at_tags": True,
        "require_angle_img_tags": True,
        "forbid_angle_tags": False,
        "require_at_tags": False,
        "require_chunks": False,
    },
    "seedance": {
        "min_words": 100,
        "max_words": 1150,
        "allow_audio": True,
        "forbid_at_tags": False,
        "require_angle_img_tags": False,
        "forbid_angle_tags": True,
        "require_at_tags": True,
        "require_chunks": False,
    },
    "kling": {
        "min_words": 90,
        "max_words": 1150,
        "allow_audio": True,
        "forbid_at_tags": False,
        "require_angle_img_tags": False,
        "forbid_angle_tags": False,  # Kling wrappers occasionally accept <<<image_N>>>
        "require_at_tags": False,    # Motion Control UI uses dedicated slots
        "require_chunks": False,
    },
    "wan": {
        "min_words": 40,
        "max_words": 160,
        "allow_audio": False,
        "forbid_at_tags": True,
        "require_angle_img_tags": False,
        "forbid_angle_tags": True,
        "require_at_tags": False,
        "require_chunks": False,
    },
    "magi": {
        "min_words": 50,
        "max_words": 360,
        "allow_audio": False,
        "forbid_at_tags": True,
        "require_angle_img_tags": False,
        "forbid_angle_tags": True,
        "require_at_tags": False,
        "require_chunks": True,
    },
    "gemini": {
        "min_words": 100,
        "max_words": 550,
        "allow_audio": True,
        "forbid_at_tags": True,
        "require_angle_img_tags": False,
        "forbid_angle_tags": True,
        "require_at_tags": False,
        "require_chunks": False,
    },
    "runway": {
        "min_words": 80,
        "max_words": 400,
        "allow_audio": True,
        "forbid_at_tags": True,
        "require_angle_img_tags": False,
        "forbid_angle_tags": True,
        "require_at_tags": False,
        "require_chunks": False,
    },
    "universal": {
        "min_words": 100,
        "max_words": 1150,
        "allow_audio": True,
        "forbid_at_tags": False,
        "require_angle_img_tags": False,
        "forbid_angle_tags": False,
        "require_at_tags": False,
        "require_chunks": False,
    },
}

PLATFORM_NAMES = [
    r"\bgenjutsu\b",
    r"\bhiggsfield\b",
    r"\bseedance\b",
    r"\bkling\b",
    r"\bwan\s*2\.[0-9]\b",
    r"\bmagi-?1\b",
    r"\bomni\s*flash\b",
    r"\brunway\b",
    r"\bmidjourney\b",
]

AUDIO_TERMS = [
    r"\baudio\s*:",
    r"\bdiegetic\b",
    r"\bfootfalls\b",
    r"\bno\s+music\b",
    r"\bno\s+score\b",
    r"\bpercussion\b",
    r"\brhythm\s+track\b",
    r"\bheavy\s+breathing\b",
    r"\bsoundtrack\b",
]

ASPECT_RATIO_RE = re.compile(r"\b(?:16:9|9:16|4:3|3:4|1:1|21:9|2\.39:1)\b")
NEGATIVE_BLOCK_RE = re.compile(r"(?im)^\s*(?:negative\s+prompt|negatives?)\s*:")
AT_TAG_RE = re.compile(r"@(?:Image|Video)\d+", re.IGNORECASE)
ANGLE_TAG_RE = re.compile(r"<<<\s*image_\d+\s*>>>", re.IGNORECASE)
CHUNK_TIMESTAMP_RE = re.compile(r"\[\s*\d+(?:\.\d+)?\s*[-–]\s*\d+(?:\.\d+)?\s*s\s*\]", re.IGNORECASE)


def validate_prompt(
    text: str,
    model: str,
    form: int,
    mouth: str,
) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    profile = MODEL_PROFILES[model]
    lower = text.lower()
    words = re.findall(r"\S+", text)
    word_count = len(words)

    if word_count == 0:
        errors.append("Prompt file is empty.")
        return errors, warnings

    # 1. Word budget check
    if word_count < profile["min_words"]:
        warnings.append(
            f"Word count ({word_count}) is below recommended minimum ({profile['min_words']}) for '{model}'. "
            "Check that isolation, physics, and lock clauses are not missing."
        )
    elif word_count > profile["max_words"]:
        msg = (
            f"Word count ({word_count}) exceeds recommended maximum ({profile['max_words']}) for '{model}'. "
            "Compress to prevent token dilution or temporal jitter."
        )
        if model in ("wan", "magi"):
            errors.append(msg)
        else:
            warnings.append(msg)

    # 2. Asset tag syntax checks
    has_at_tags = bool(AT_TAG_RE.search(text))
    has_angle_tags = bool(ANGLE_TAG_RE.search(text))

    if profile["forbid_at_tags"] and has_at_tags:
        errors.append(
            f"Found @Image/@Video tag(s), which are incompatible with '{model}'. "
            "Use model-native syntax (e.g., <<<image_N>>> for Genjutsu or natural handles for slot-based models)."
        )
    if profile["require_at_tags"] and not has_at_tags:
        warnings.append(
            f"No @Video1/@Image1 tags found for '{model}'. Explicitly bind uploaded assets with @Video1 and @Image1."
        )
    if profile["forbid_angle_tags"] and has_angle_tags:
        errors.append(
            f"Found <<<image_N>>> tag(s), which are not native to '{model}'. "
            "Replace with @Image1 (Seedance/Kling) or natural reference phrases (Gemini/Wan/Runway)."
        )
    if profile["require_angle_img_tags"] and not has_angle_tags:
        warnings.append(
            "Genjutsu prompt has no <<<image_N>>> reference tags. Attach order tags are expected unless text-only."
        )
    if model == "genjutsu" and "attached motion transfer video" not in lower:
        errors.append(
            "Genjutsu requires referring to the untagged driving video verbatim as 'the attached motion transfer video'."
        )
    if profile["require_chunks"] and not CHUNK_TIMESTAMP_RE.search(text):
        errors.append(
            "MAGI-1 prompt lacks timeline chunk headers (e.g., '[0-2s]: ... [2-4s]: ...'). "
            "Segment the prompt into 1-3s causal chunks."
        )

    # 3. Audio leakage check for visual-only models
    if not profile["allow_audio"]:
        found_audio = [pat for pat in AUDIO_TERMS if re.search(pat, lower)]
        if found_audio:
            errors.append(
                f"Visual-only model '{model}' received audio/sound cues ({len(found_audio)} match(es)). "
                "Remove all audio, music, breathing, and dialogue-sound instructions."
            )

    # 4. Universal hygiene checks
    leaked_platforms = [p for p in PLATFORM_NAMES if re.search(p, lower)]
    if leaked_platforms:
        errors.append(
            "Platform or model name leaked inside the prompt text. "
            "Remove generator/tool names from the deliverable prompt."
        )
    if NEGATIVE_BLOCK_RE.search(text):
        errors.append(
            "Found separate 'Negative Prompt:' section header. Keep constraints inline instead."
        )
    if ASPECT_RATIO_RE.search(text):
        warnings.append(
            "Found an aspect ratio token (e.g., 16:9 or 9:16) inside the prompt. Configure aspect ratio in generator UI instead."
        )

    # 5. Mouth-lock consistency checks (for audio/character-capable models)
    if profile["allow_audio"]:
        if mouth == "closed":
            if not any(kw in lower for kw in ("mouth", "speak", "no dialogue", "silent", "no human speech")):
                warnings.append(
                    "Mouth lock is 'closed', but prompt does not explicitly lock mouths closed or prohibit speech."
                )
            # Detect contradictory phrasing from older templates ("mouths open pulling air")
            if re.search(r"\bmouths?\s+open\b(?!\s+only|\s+slightly|\s+subtly)", lower):
                warnings.append(
                    "Detected 'mouth(s) open' alongside closed-mouth lock. Prefer 'closed or subtly parted for breathing only' to avoid triggering lip-sync."
                )
        elif mouth == "exact":
            if not re.search(r'["“][^"”]{2,}["”]', text):
                errors.append(
                    "Mouth lock is 'exact', but no quoted verbatim script line was found in the prompt."
                )
        elif mouth == "match":
            if "mouth" not in lower:
                warnings.append(
                    "Mouth lock is 'match', but prompt does not instruct mouths to match the driving video's mouth movement."
                )

    # 6. Form-specific structural checks
    if form == 3 and profile["allow_audio"]:
        if not any(kw in lower for kw in ("camera is ignored", "ignoring its original camera", "built fresh", "rebuilt camera")):
            warnings.append(
                "Form 3 (New Camera) should explicitly instruct the model to ignore the driving video's original camera."
            )
    elif form == 4:
        has_preserve = any(kw in lower for kw in ("unchanged", "preserve", "identical", "untouched"))
        has_occlusion = any(kw in lower for kw in ("occlu", "in front of", "finger", "grip", "wrap"))
        has_optics = any(kw in lower for kw in ("re-light", "relight", "lighting", "shadow", "grain", "motion blur"))
        if not has_preserve:
            errors.append(
                "Form 4 (Swap) lacks a Scene Preservation Lock stating that untouched elements remain unchanged."
            )
        if not has_occlusion:
            warnings.append(
                "Form 4 (Swap) should explicitly specify foreground occlusion or grip/contact priority so swapped elements don't clip."
            )
        if not has_optics:
            warnings.append(
                "Form 4 (Swap) should explicitly specify lighting, shadow, motion blur, or grain integration to prevent a pasted-on look."
            )

    # 7. Genjutsu max 4 CRITICAL blocks check (excluding NO ON-SCREEN TEXT)
    if model == "genjutsu":
        crit_headers = re.findall(r"(?m)^([A-Z0-9 _-]+)\s*[—-]\s*CRITICAL\s*:", text)
        scene_crits = [h.strip() for h in crit_headers if "ON-SCREEN TEXT" not in h]
        if len(scene_crits) > 4:
            errors.append(
                f"Genjutsu prompt has {len(scene_crits)} scene CRITICAL blocks ({', '.join(scene_crits)}). Maximum allowed is 4."
            )

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate a VideoEdit motion-transfer or subject/object swap prompt against model rules."
    )
    parser.add_argument(
        "prompt_file",
        help="Path to text file containing the generated prompt (use '-' to read from stdin).",
    )
    parser.add_argument(
        "--model",
        choices=sorted(MODEL_PROFILES.keys()),
        default="universal",
        help="Target AI video generator profile (default: universal).",
    )
    parser.add_argument(
        "--form",
        type=int,
        choices=[1, 2, 3, 4],
        required=True,
        help="Editing form: 1=Body Copy, 2=Camera Copy, 3=Body Copy + New Camera, 4=Subject/Object Swap.",
    )
    parser.add_argument(
        "--mouth",
        choices=["closed", "exact", "match", "preserve"],
        default="closed",
        help="Mouth lock mode (use 'preserve' for Form 4 object-only swaps where original speakers stay untouched).",
    )
    args = parser.parse_args()

    if args.prompt_file == "-":
        text = sys.stdin.read()
        source_label = "<stdin>"
    else:
        path = Path(args.prompt_file)
        if not path.is_file():
            print(f"ERROR: Prompt file not found at '{path}'.", file=sys.stderr)
            print("HINT: Pass a valid .txt file path or use '-' to pipe prompt text via stdin.", file=sys.stderr)
            sys.exit(2)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: Could not read '{path}': {exc}", file=sys.stderr)
            sys.exit(2)
        source_label = str(path)

    errors, warnings = validate_prompt(text, args.model, args.form, args.mouth)
    word_count = len(re.findall(r"\S+", text))

    print(f"VideoEdit Prompt Validation | source={source_label} | model={args.model} | form={args.form} | mouth={args.mouth} | words={word_count}")
    print("-" * 72)
    for w in warnings:
        print(f"WARN : {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if not errors and not warnings:
        print("PASS : Prompt satisfies all checks with 0 errors and 0 warnings.")
        sys.exit(0)
    elif not errors:
        print(f"PASS : 0 errors, {len(warnings)} warning(s). Review warnings before delivery.")
        sys.exit(0)
    else:
        print(f"FAIL : {len(errors)} error(s), {len(warnings)} warning(s). Fix errors and re-run.")
        sys.exit(1)


if __name__ == "__main__":
    main()
