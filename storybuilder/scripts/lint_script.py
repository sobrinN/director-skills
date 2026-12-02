#!/usr/bin/env python3
"""
lint_script.py - Deterministic validator for StoryBuilder production scripts.

Checks:
1. Required Production Dossier header fields and Screenplay markers are present.
2. Zero unresolved placeholders ([TBD], TODO, FIXME) or inline bracketed dialogue tags.
3. Zero downstream prompt scaffolding (ACTING TASK, SCENE CONTEXT, @tags, aspect ratios, sequencing tags).
4. Zero camera, lens, optics, lighting-temp, or edit-grid jargon owned by anamorphic/shotwriter.
5. Zero forbidden camera/film/AI-platform/studio/IP brand names.
6. Performance & visual hygiene warnings (facial choreography, emotion adverbs, unfilmable mood clichés).
7. Dialogue breathability heuristic (flags overly long uninterrupted monologues).

Dependencies: Python 3.8+ Standard Library only.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

# Dialogue blocks above ~45 words without an intervening physical action beat become hard
# to segment cleanly into natural 3-6 second (~6-17 word) clips for downstream video/lip-sync tools.
MAX_UNBROKEN_DIALOGUE_WORDS = 45

# Required top-level sections in the Production Dossier front matter.
REQUIRED_HEADER_PATTERNS: List[Tuple[str, str]] = [
    ("TITLE", r"(?m)^TITLE:\s*\S+"),
    ("FORMAT", r"(?m)^FORMAT:\s*\S+"),
    ("VISUAL STYLE", r"(?m)^VISUAL STYLE:\s*\S+"),
    ("SPOKEN LANGUAGE", r"(?m)^SPOKEN LANGUAGE:\s*\S+"),
    ("LOGLINE", r"(?m)^LOGLINE:\s*\S+"),
    ("STORY GOAL", r"(?m)^STORY GOAL:\s*\S+"),
    ("CAST section", r"(?m)^CAST(?::\s*\S+|\s*$)"),
    ("LOCATIONS section", r"(?m)^LOCATIONS\s*$"),
]

# Screenplay structural anchors.
RE_FADE_IN = re.compile(r"(?m)^FADE IN:\s*$")
RE_FADE_OUT = re.compile(r"(?m)^FADE OUT\.?\s*$")
RE_SLUGLINE = re.compile(r"(?m)^(?:INT\.|EXT\.|INT\./EXT\.|EXT\./INT\.)\s+[A-Z0-9][^\n]+$")

# Unresolved placeholders.
RE_PLACEHOLDER = re.compile(r"\b(?:TBD|TODO|FIXME|INSERT HERE)\b|\[(?:TBD|TODO|INSERT[^\]]*)\]", re.IGNORECASE)

# Downstream prompt syntax / scaffolding that must never leak into a Stage-0 script.
DOWNSTREAM_LEAK_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("ACTING TASK block", re.compile(r"\bACTING TASK\b")),
    ("PERFORMANCE CONTINUITY block", re.compile(r"\bPERFORMANCE CONTINUITY\b")),
    ("Shotwriter layer header", re.compile(r"\b(?:SCENE CONTEXT|ACTIVE REFERENCES|POSITIVE LOCKS|FIRST FRAME|END STATE|FORMAT MODE|OUTPUT SETTINGS|LOCATION MAP|NEGATIVE PROMPT)\b")),
    ("Sequencing markup", re.compile(r"\[TAG:|Causal Anchor:|\bCHAIN CHECK\b")),
    ("Generator asset tag", re.compile(r"(?:@[A-Za-z]+\d+|<<<\s*image_\d+\s*>>>)")),
    ("Aspect ratio token", re.compile(r"\b(?:16:9|9:16|2\.39:1|2\.35:1|4:3|1:1)\b")),
    ("3-panel character sheet prompt jargon", re.compile(r"\b(?:three-panel|3-panel|turnaround sheet|neutral-gray circle|gray circle covering the head)\b", re.IGNORECASE)),
]

# Cinematography, optics, and edit-grid terms owned by anamorphic / shotwriter.
CAMERA_OPTICS_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("Camera movement jargon", re.compile(r"\b(?:dolly[- ]in|dolly[- ]out|whip[- ]pan|push[- ]in|pull[- ]back|rack[- ]focus|pan left|pan right|tilt up|tilt down|tracking shot|steadicam|crane shot|handheld camera)\b", re.IGNORECASE)),
    ("Lens / aperture / optics jargon", re.compile(r"\b(?:(?:14|18|21|24|28|32|35|40|50|65|75|85|100|135|200)\s?mm|\d{2,3}\s?mm\s+(?:lens|prime|anamorphic|focal)|T[1-9]\.\d|T-stop|f/\d(?:\.\d)?|FOV|oval bokeh|bokeh|anamorphic|streak flare|lens flare|halation|diopter|ND filter|\d{4}K)\b", re.IGNORECASE)),
    ("Shot label / edit grid jargon", re.compile(r"\b(?:HARD CUT|SHOT\s+\d+|CLOSE ON|ANGLE ON|ECU|MCU|POV SHOT)\b")),
    ("Shot size jargon", re.compile(r"\b(?:extreme close[- ]up|medium close[- ]up|close[- ]up|wide shot|medium shot|establishing shot|over[- ]the[- ]shoulder shot)\b", re.IGNORECASE)),
]

# Forbidden brand, tool, studio, and IP tokens across the downstream pipeline.
# Contextual matching avoids false positives on ordinary nouns like an airport/fashion "runway" or character name "Sora".
FORBIDDEN_BRANDS_RE = re.compile(
    r"\b(?:ARRI|Kodak|Cooke|Panavision|Leica|Zeiss|Seedance|Kling|Midjourney|RunwayML|Runway\s+(?:Gen[- ]?\d|AI|video)|Higgsfield|Suno|ElevenLabs|OpenAI\s+Sora|Sora\s*\d|Google\s+Veo|Veo\s*\d|Pixar|Ghibli|Disney|DreamWorks|Unreal Engine|cinema-worldbuilder)\b",
    re.IGNORECASE,
)

# Facial choreography, emotion adverbs, and unfilmable cues stripped by `acting`.
FACIAL_CHOREOGRAPHY_RE = re.compile(
    r"\b(?:eyes widen|eyes narrow|brows? furrow|brows? lift|eyebrows? raise|mouth trembles?|lips? quiver|tears? well|jaw drops?|stares? into space|looks? conflicted|looks? sad|looks? angry|looks? nervous|feels? torn|feels? guilty)\b",
    re.IGNORECASE,
)
EMOTION_ADVERBS_RE = re.compile(
    r"\b(?:sadly|angrily|nervously|anxiously|fearfully|happily|desperately|guiltily|bitterly|coldly|warmly|tenderly)\b",
    re.IGNORECASE,
)
VAGUE_AESTHETIC_RE = re.compile(
    r"\b(?:cinematic|photorealistic|hyperrealistic|ultra-realistic|8k|4k resolution|masterpiece|epic lighting)\b",
    re.IGNORECASE,
)

# Inline bracketed stage tags inside dialogue lines (e.g., [whispers], [laughs]).
INLINE_BRACKET_TAG_RE = re.compile(r"\[[a-zA-Z][a-zA-Z\s-]{1,24}\]")

# Standard screenplay character cue line (ALL CAPS, optional (V.O.)/(O.S.)/(CONT'D)).
CHARACTER_CUE_RE = re.compile(r"^[A-Z][A-Z0-9 .'-]{1,35}(?:\s+\((?:V\.O\.|O\.S\.|CONT'D|FILTERED)\))?$")


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text))


def lint_script(text: str) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    stripped = text.strip()
    if not stripped:
        errors.append("Script input is empty. Provide a complete production script file or pipe text via --stdin.")
        return errors, warnings

    # 1. Check strict script-only boundaries (no conversational preamble/outro) and Production Dossier headers
    if not re.match(r"^TITLE:\s*\S+", stripped):
        errors.append("Output must start directly with 'TITLE: ...' (remove any conversational preamble before the script).")

    for label, pattern in REQUIRED_HEADER_PATTERNS:
        if not re.search(pattern, stripped):
            errors.append(f"Missing required Production Dossier section/field: {label}.")

    if not re.search(r"\bSTAKES:\s*\S+", stripped):
        warnings.append("Missing 'STAKES:' field alongside STORY GOAL. Naming what failure costs gives downstream sequencing and acting real jeopardy.")

    # Extract CAST section body (between CAST and LOCATIONS/HERO PROPS/---) to avoid false warnings
    # on characterless product commercials or voiceover-only promos.
    cast_inline_none = re.search(r"(?m)^CAST:\s*none\b", stripped, re.IGNORECASE)
    cast_section_match = re.search(
        r"(?ms)^CAST\s*\n(.*?)(?=^(?:LOCATIONS\s*$|HERO PROPS(?:\s*&\s*PRODUCTS)?\s*$|---\s*$)|\Z)",
        stripped,
    )
    if cast_section_match and not cast_inline_none:
        cast_body = cast_section_match.group(1).strip()
        is_no_onscreen_cast = bool(re.match(r"^-?\s*none\b", cast_body, re.IGNORECASE))
        cast_entries = re.findall(r"(?m)^-\s+(.+)$", cast_body)
        is_vo_only = bool(cast_entries) and all("(V.O.)" in entry for entry in cast_entries)

        if is_vo_only:
            if "Voice:" not in cast_body:
                warnings.append("Voiceover-only CAST dossier should include 'Voice:' to lock narration register, texture, and pace.")
        elif not is_no_onscreen_cast:
            for subfield in ("Visual:", "Wardrobe:", "Voice:", "Given Circumstances:"):
                if subfield not in cast_body:
                    warnings.append(
                        f"CAST dossier does not include '{subfield}'. Include Visual, Wardrobe, Voice, and Given Circumstances so downstream fidicast/acting/characterperformance skills have full specs."
                    )

    if not re.search(r"(?m)^HERO PROPS(?:\s*&\s*PRODUCTS)?\s*$", stripped):
        warnings.append("Missing 'HERO PROPS' (or 'HERO PROPS & PRODUCTS') section in the Production Dossier (omit only if the piece genuinely uses zero story-critical props or products).")

    # 2. Check Screenplay structure
    fade_in_match = RE_FADE_IN.search(stripped)
    if not fade_in_match:
        errors.append("Missing screenplay start marker 'FADE IN:'.")

    sluglines = RE_SLUGLINE.findall(stripped)
    if not sluglines:
        errors.append("No standard ALL-CAPS scene heading found (expected 'INT. ...' or 'EXT. ...').")

    fade_out_match = RE_FADE_OUT.search(stripped)
    if not fade_out_match:
        warnings.append("Missing closing screenplay marker 'FADE OUT.'.")
    elif stripped[fade_out_match.end():].strip():
        errors.append("Found trailing commentary after 'FADE OUT.'. StoryBuilder must output strictly the professional script with no outro.")

    # 3. Unresolved placeholders
    placeholders = RE_PLACEHOLDER.findall(stripped)
    if placeholders:
        errors.append(
            f"Found unresolved placeholder(s): {sorted(set(placeholders))[:5]}. Resolve every detail with the user before delivering the final script."
        )

    # 4. Downstream prompt scaffolding leaks
    for label, regex in DOWNSTREAM_LEAK_PATTERNS:
        matches = regex.findall(stripped)
        if matches:
            errors.append(
                f"Downstream leakage detected ({label}): {sorted(set(matches))[:5]}. StoryBuilder outputs strictly the script—remove downstream prompt syntax."
            )

    # 5. Camera / optics / edit jargon
    for label, regex in CAMERA_OPTICS_PATTERNS:
        matches = regex.findall(stripped)
        if matches:
            errors.append(
                f"Cinematography/edit jargon detected ({label}): {sorted(set(matches))[:5]}. Leave camera movement, lenses, optics, and shot labels to anamorphic/shotwriter."
            )

    # 6. Forbidden brands / tools / studios
    brands = FORBIDDEN_BRANDS_RE.findall(stripped)
    if brands:
        errors.append(
            f"Forbidden brand/platform/studio name(s) detected: {sorted(set(brands))[:5]}. Describe visual craft in concrete material terms instead."
        )

    # 7. Screenplay-body specific checks (after FADE IN: if present, else whole text)
    screenplay_body = stripped[fade_in_match.end():] if fade_in_match else stripped

    facial = FACIAL_CHOREOGRAPHY_RE.findall(screenplay_body)
    if facial:
        warnings.append(
            f"Facial choreography or unfilmable state cue(s) in screenplay: {sorted(set(facial))[:5]}. Replace with concrete physical business and visible targets so 'acting' does not have to strip them."
        )

    adverbs = EMOTION_ADVERBS_RE.findall(screenplay_body)
    if adverbs:
        warnings.append(
            f"Emotion adverb(s) in screenplay: {sorted(set(adverbs))[:5]}. Show pressure through physical terrain and subtext instead of adverbs."
        )

    vague = VAGUE_AESTHETIC_RE.findall(stripped)
    if vague:
        warnings.append(
            f"Vague aesthetic buzzword(s) detected: {sorted(set(vague))[:5]}. Replace with concrete palette, surface, and practical-light descriptions."
        )

    # 8. Inspect dialogue blocks for inline bracket tags and unbroken length
    lines = screenplay_body.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # Skip sluglines, transitions, and blank lines
        if (
            line
            and not RE_SLUGLINE.match(line)
            and not line.endswith(":")
            and not line.startswith("FADE ")
            and CHARACTER_CUE_RE.match(line)
        ):
            speaker = line
            dialogue_lines: List[str] = []
            j = i + 1
            while j < len(lines):
                nxt = lines[j].strip()
                if not nxt:
                    break
                # Ignore brief standard parentheticals like (quietly) only for word count,
                # but still warn if bracketed tags appear.
                if INLINE_BRACKET_TAG_RE.search(nxt):
                    errors.append(
                        f"Inline bracketed stage tag found in {speaker}'s dialogue: '{nxt}'. Remove [bracketed] tags so downstream lip-sync models never render text on screen."
                    )
                if not (nxt.startswith("(") and nxt.endswith(")")):
                    dialogue_lines.append(nxt)
                j += 1

            joined = " ".join(dialogue_lines)
            wc = count_words(joined)
            if wc > MAX_UNBROKEN_DIALOGUE_WORDS:
                warnings.append(
                    f"{speaker} has an unbroken dialogue block of {wc} words (>{MAX_UNBROKEN_DIALOGUE_WORDS}). Consider breaking long speeches with physical business so downstream clips stay cleanly segmentable."
                )
            i = j
        else:
            i += 1

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a StoryBuilder production script for structure, hygiene, and zero downstream leakage."
    )
    parser.add_argument("script_path", nargs="?", help="Path to the script text/markdown file to validate.")
    parser.add_argument("--stdin", action="store_true", help="Read the script content from standard input.")
    args = parser.parse_args()

    if args.stdin:
        text = sys.stdin.read()
        source_label = "<stdin>"
    elif args.script_path:
        path = Path(args.script_path)
        if not path.is_file():
            print(f"ERROR: Script file not found: '{path}'. Pass an existing file path or use --stdin.", file=sys.stderr)
            return 2
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: Could not read '{path}': {exc}", file=sys.stderr)
            return 2
        source_label = str(path)
    else:
        parser.print_help()
        print("\nERROR: Provide either a script file path or --stdin.", file=sys.stderr)
        return 2

    errors, warnings = lint_script(text)

    print(f"\nLinting StoryBuilder script: {source_label}")
    print("=" * 60)
    for warn in warnings:
        print(f"WARN : {warn}")
    for err in errors:
        print(f"ERROR: {err}")
    print("=" * 60)
    print(f"Results: {len(errors)} Error(s), {len(warnings)} Warning(s)")

    if errors:
        print("FAIL: Fix all errors before delivering the final script.")
        return 1

    print("PASS: Script satisfies all StoryBuilder structural and boundary rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
