#!/usr/bin/env python3
"""Lint an AI-video prompt against Shotwriter's deterministic rules.

Usage:
    python3 scripts/lint_prompt.py prompt.txt [--duration 10] [--max-words 250]
    cat prompt.txt | python3 scripts/lint_prompt.py - --duration 10

Checks (ERROR fails the run with exit code 1; WARN and INFO are advice):
    ERROR  timed stages overlap, leave gaps, do not start at 0, or miss --duration
    ERROR  @tag used in the body but not declared under ACTIVE REFERENCES
    WARN   @tag declared but never used; stage without END STATE; unlocked cuts
    WARN   unsanctioned negations; camera/lens/film/director names
    WARN   emotion labels / facial choreography outside ACTING TASK blocks
    WARN   shot numbers referenced inside ACTING TASK blocks
    WARN   context leaks ("as above", "previous shot", "scene 3")
    WARN   style words opening the prompt (line 1 or first content line)
    WARN   single-shot stated duration contradicts --duration
    INFO   vague speed words without a nearby numeric speed/time; lens mm in text;
           FOV degrees outside the step set; multishot without "no drift";
           dialogue without a subtitle lock; word count above --max-words

The script reads only the prompt text. It never calls a network or a model.
"""
import argparse
import re
import sys

# FOV steps from references/camera-and-light.md, plus 57 accepted from the
# anamorphic skill (40 mm). Discrete steps keep multishots from drifting.
FOV_STEPS = {180, 107, 84, 63, 57, 47, 29, 18, 12, 8}

# Sanctioned negative phrases: closing exclusions, cut locks, inheritance locks,
# anti-impact locks, and anamorphic's standard artifact blockers.
NEGATION_OK = re.compile(
    r"(no (subtitles?|captions?|on-screen text|text|watermarks?|logos?|"
    r"cloned(?: or duplicated)? elements?|duplicated elements?|"
    r"cgi(?: or render look)?|render look|other cuts?|extra cuts?|drift|"
    r"impact point)"
    r"|without (subtitles?|captions?|on-screen text)"
    r"|(does|do) not cut"
    r"|(is|are) not inherited"
    r"|not inherited"
    r"|not strikes?)",
    re.I,
)
NEGATION = re.compile(
    r"\b(no|not|never|don'?t|doesn'?t|isn'?t|won'?t|can'?t|without|avoid)\b", re.I
)

# Camera, lens, film stock makers and directors. Avoid ambiguous single words
# like "bay" (harbor bay) or "fuji" (Mount Fuji).
FORBIDDEN_NAMES = [
    "arri", "alexa", "red komodo", "red raptor", "red v-raptor", "sony venice",
    "sony fx", "canon", "panavision", "cooke", "zeiss", "leica", "kodak",
    "fujifilm", "fuji eterna", "fuji velvia", "imax", "gopro", "go pro",
    "blackmagic", "nolan", "kubrick", "fincher", "spielberg", "tarantino",
    "villeneuve", "wes anderson", "scorsese", "ridley scott", "deakins",
    "lubezki", "michael bay",
]

# Emotion labels and facial choreography belong to the acting skill.
ACTING_WORDS = re.compile(
    r"\b(sadly|angrily|nervously|happily|anxiously|excitedly|fearfully|"
    r"guilty|betrayed|devastated|frowning|grimaces?|"
    r"looks? (sad|angry|scared|happy|nervous|shocked|tense)|"
    r"acts? (shocked|scared|sad|angry)|"
    r"eyes widen|brows? (lift|furrow)|lips? (quiver|tremble)|"
    r"mouth trembles|jaw clenches|tears well|catch-?lights?|"
    r"(glassy|dead) eyes|stares into space)\b",
    re.I,
)

LEAK = re.compile(
    r"\b(as above|previous (shot|scene|generation)|continues? from|"
    r"same as before|as in the last|scene \d+)\b",
    re.I,
)

STYLE_OPENER = re.compile(
    r"\b(cinematic|epic|8k|4k|photoreal|style of|masterpiece)\b", re.I
)
SPEED_WORDS = re.compile(r"\b(fast|quickly|slow|slowly|rapid(?:ly)?)\b", re.I)
NEARBY_UNIT = re.compile(r"\b\d+(?:\.\d+)?\s*(?:km/h|m/s|mph|s|sec|seconds?)\b", re.I)

# Match both canonical "0.0–4.0s — SHOT 1" and Kling/Wan "Shot 1 (0-3s):" / "[0-3s]:"
STAGE_LEAD = re.compile(
    r"^\s*(\d+(?:\.\d+)?)\s*s?\s*(?:–|—|-|to)\s*(\d+(?:\.\d+)?)\s*s\b", re.I
)
STAGE_SHOT = re.compile(
    r"^\s*shot\s+\d+\s*[\(\[]\s*(\d+(?:\.\d+)?)\s*s?\s*(?:–|—|-|to)\s*(\d+(?:\.\d+)?)\s*s?\s*[\)\]]",
    re.I,
)

# Standard section headings (uppercase words, at least 4 chars).
HEADING = re.compile(r"^(?!ACTING TASK)[A-Z][A-Z0-9 /\-]{3,}\s*$")

# Known ACTING TASK internal field prefixes.
ACTING_FIELD = re.compile(
    r"^(ACTING TASK|SCENE DIRECTION|MOTIVE|GOAL|OBSTACLE|TACTIC|"
    r"MOMENT TO MOMENT|PERFORMANCE CONTINUITY|\s*-\s)",
    re.I,
)

# Asset tags: space-separated numbered uploads (@Image 1, @Video 2, @Audio 1)
# OR contiguous handles (@char_hero, @image1). Never swallows trailing body numbers.
TAG_RE = re.compile(r"@(?:(?:Image|Video|Audio)\s+\d+|[A-Za-z][\w]*)\b")

# Match FOV degrees only when tied to FOV / field of view / lens wording (avoids
# tilt/downward/shutter/temperature degrees like "45° downward" or "180° shutter").
FOV_DEG_BEFORE = re.compile(
    r"(\d{1,3})\s?°\s*(?:diagonal\s+)?(?:fov|field of view|lens|wide|tele|super-tele|fisheye)",
    re.I,
)
FOV_DEG_AFTER = re.compile(
    r"\b(?:fov|field of view)\s*(?:of\s*|is\s*|:?\s*)(\d{1,3})\s?°", re.I
)

# Match camera lens focal lengths in mm while ignoring "35mm film" or physical sizes.
LENS_MM = re.compile(
    r"\b(1[0-9]|2[0-9]|3[0-9]|4[0-9]|50|7[05]|85|100|105|135|180|200|300|400)\s?mm\b"
    r"(?!\s*(?:film|stock|negative|thick|wide|below|above|rain|bolt|gap|margin|drop|stroke))",
    re.I,
)

QUOTED_SPEECH = re.compile(r'"[^"\n]{1,300}"')
SINGLE_SHOT_DURATION = re.compile(
    r"\b(\d+(?:\.\d+)?)\s*(?:-|\s)?seconds?\s+(?:shot|clip|take|generation|video|oner)\b",
    re.I,
)


def parse_stage(line):
    m = STAGE_LEAD.match(line) or STAGE_SHOT.match(line)
    if m:
        return float(m.group(1)), float(m.group(2))
    return None


def split_acting_blocks(lines):
    """Separate ACTING TASK lines from body lines without swallowing trailing prose."""
    body, acting_lines = [], []
    inside = False
    saw_blank = False
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("ACTING TASK"):
            inside = True
            saw_blank = False
            acting_lines.append((i, line))
            body.append("")
            continue
        if inside:
            if not stripped:
                saw_blank = True
                body.append("")
                continue
            if HEADING.match(stripped) or parse_stage(line):
                inside = False
                saw_blank = False
                body.append(line)
                continue
            if saw_blank and not ACTING_FIELD.match(line):
                # A blank line followed by non-acting prose exits the acting block.
                inside = False
                saw_blank = False
                body.append(line)
                continue
            saw_blank = False
            acting_lines.append((i, line))
            body.append("")
            if stripped.upper().startswith("PERFORMANCE CONTINUITY"):
                inside = False
            continue
        body.append(line)
    return body, acting_lines


def extract_active_references(lines):
    """Extract ACTIVE REFERENCES section up to the next blank line or ALL-CAPS heading."""
    in_refs = False
    ref_lines = []
    other_lines = []
    for line in lines:
        stripped = line.strip()
        if not in_refs and stripped == "ACTIVE REFERENCES":
            in_refs = True
            continue
        if in_refs:
            if not stripped or HEADING.match(stripped) or parse_stage(line):
                in_refs = False
                other_lines.append(line)
            else:
                ref_lines.append(line)
        else:
            other_lines.append(line)
    return "\n".join(ref_lines), "\n".join(other_lines)


def lint(text, duration, max_words):
    findings = []  # (level, line_no or 0, message)
    lines = text.splitlines()
    body_lines, acting_lines = split_acting_blocks(lines)

    def add(level, n, msg):
        findings.append((level, n, msg))

    # ---- light guard on ACTING TASK blocks ---------------------------------
    for n, line in acting_lines:
        if re.search(r"\bshot\s+\d+\b", line, re.I):
            add("WARN", n, 'ACTING TASK references a shot number: key acting beats by timestamp or dialogue only')

    # ---- timeline math -----------------------------------------------------
    stages = []
    for i, line in enumerate(lines, 1):
        parsed = parse_stage(line)
        if parsed:
            stages.append((i, parsed[0], parsed[1]))
    if stages:
        tol = 0.011  # timecodes are written to at most 2 decimal places
        if abs(stages[0][1]) > tol:
            add("ERROR", stages[0][0], f"first stage starts at {stages[0][1]}s, expected 0")
        for (_, _, prev_end), (n, start, end) in zip(stages, stages[1:]):
            if start - prev_end > tol:
                add("ERROR", n, f"gap: previous stage ends at {prev_end}s, this one starts at {start}s")
            elif prev_end - start > tol:
                add("ERROR", n, f"overlap: previous stage ends at {prev_end}s, this one starts at {start}s")
        for n, start, end in stages:
            if end <= start:
                add("ERROR", n, f"stage ends ({end}s) before it starts ({start}s)")
        if duration is not None and abs(stages[-1][2] - duration) > tol:
            add("ERROR", stages[-1][0],
                f"last stage ends at {stages[-1][2]}s but --duration is {duration}s")
        end_states = len(re.findall(r"END STATE", text))
        if end_states < len(stages):
            add("WARN", 0, f"{len(stages)} stages but {end_states} END STATE lines")
    elif duration is not None:
        # Single-shot prompt: check if an explicitly stated duration contradicts --duration.
        for i, line in enumerate(body_lines, 1):
            for dm in SINGLE_SHOT_DURATION.finditer(line):
                stated = float(dm.group(1))
                if abs(stated - duration) > 0.011:
                    add("WARN", i,
                        f'prompt states "{dm.group(0)}" but --duration is {duration}s')

    multishot = len(stages) > 1 or re.search(r"\bHARD CUT|SHOT 2|CUT 2\b", text) is not None
    if multishot:
        if not re.search(r"(does|do) not cut on its own|cuts only at", text, re.I):
            add("WARN", 0, "cuts are specified but not locked "
                           "(add: cuts only at the stated points, the camera does not cut on its own)")
        if not re.search(r"no drift", text, re.I):
            add("INFO", 0, 'multishot: add "no drift mid-segment" to OPTICS')

    # ---- tags --------------------------------------------------------------
    refs_text, rest_text = extract_active_references(lines)
    declared = {t.strip() for t in TAG_RE.findall(refs_text)}
    if declared:
        used = {t.strip() for t in TAG_RE.findall(rest_text)}
        for t in sorted(used - declared):
            add("ERROR", 0, f"{t} is used but not declared under ACTIVE REFERENCES")
        for t in sorted(declared - used):
            add("WARN", 0, f"{t} is declared but never used in the body")
    elif TAG_RE.search(text) and not re.search(r"@(?:(?:Image|Video|Audio)\s+\d+|\w+)\s*(=|is\b)", text):
        add("INFO", 0, "@tags are used without an ACTIVE REFERENCES role declaration")

    # ---- negations / names / acting / leaks / vague words ------------------
    for i, line in enumerate(body_lines, 1):
        if not line.strip():
            continue
        # Strip quoted dialogue before scanning for negations and acting words so
        # spoken lines ("No, I don't know") do not trigger false warnings.
        no_dialogue = QUOTED_SPEECH.sub('""', line)
        scrubbed = NEGATION_OK.sub("", no_dialogue)
        seen_negs = set()
        for mm in NEGATION.finditer(scrubbed):
            word = mm.group(0).lower()
            if word not in seen_negs:
                seen_negs.add(word)
                add("WARN", i, f'negation "{mm.group(0)}": rewrite as the target state '
                               "(unless it is a closing no-subtitles/text/watermark line)")
        low = no_dialogue.lower()
        for name in FORBIDDEN_NAMES:
            if re.search(rf"\b{re.escape(name)}\b", low):
                add("WARN", i, f'equipment/director name "{name}": describe the look instead')
        for am in ACTING_WORDS.finditer(no_dialogue):
            add("WARN", i, f'"{am.group(0)}": emotion/face cue belongs in an ACTING TASK block')
        for lk in LEAK.finditer(no_dialogue):
            add("WARN", i, f'context leak "{lk.group(0)}": each prompt is sealed')
        for sm in SPEED_WORDS.finditer(no_dialogue):
            window = no_dialogue[max(0, sm.start() - 40):sm.end() + 40]
            if not NEARBY_UNIT.search(window):
                add("INFO", i, f'speed word "{sm.group(0)}" with no nearby numeric unit: prefer km/h or seconds')
                break
        if LENS_MM.search(no_dialogue):
            add("INFO", i, "mm focal length in text: prefer FOV in degrees (planning unit only)")
        for fm in list(FOV_DEG_BEFORE.finditer(no_dialogue)) + list(FOV_DEG_AFTER.finditer(no_dialogue)):
            deg = int(fm.group(1))
            if deg not in FOV_STEPS:
                add("INFO", i, f"{deg}° is not a FOV step ({sorted(FOV_STEPS, reverse=True)})")

    # ---- style prefix (check first content line, even under a heading) -----
    first_content = None
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            continue
        if HEADING.match(stripped):
            continue
        first_content = (idx, stripped)
        break
    if first_content and STYLE_OPENER.search(first_content[1]):
        add("WARN", first_content[0],
            "style words open the prompt: distribute style to its home layer, technical style at the end")

    # ---- dialogue ----------------------------------------------------------
    if re.search(r'"[^"]{3,}"', text) and not re.search(r"subtitle|caption|on-screen text", text, re.I):
        add("INFO", 0, "dialogue present: consider a closing no-subtitles line if the tool burns captions in")

    # ---- length ------------------------------------------------------------
    words = len(text.split())
    if max_words is not None and words > max_words:
        add("INFO", 0, f"{words} words exceeds --max-words {max_words}: trim atmosphere/style first")

    return findings


def main():
    ap = argparse.ArgumentParser(description="Lint an AI-video prompt (Shotwriter rules).")
    ap.add_argument("path", help="prompt file, or - for stdin")
    ap.add_argument("--duration", type=float, help="generation length in seconds; checks the last stage")
    ap.add_argument("--max-words", type=int, help="word ceiling of the target generator")
    args = ap.parse_args()

    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
    except OSError as exc:
        print(f"ERROR: cannot read {args.path}: {exc.strerror}. Pass a prompt file path or - for stdin.")
        return 2
    if not text.strip():
        print("ERROR: prompt is empty.")
        return 2

    findings = lint(text, args.duration, args.max_words)
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    for level, n, msg in sorted(findings, key=lambda f: (order[f[0]], f[1])):
        where = f" [line {n}]" if n else ""
        print(f"{level}{where}: {msg}")
    errors = sum(1 for f in findings if f[0] == "ERROR")
    warns = sum(1 for f in findings if f[0] == "WARN")
    infos = sum(1 for f in findings if f[0] == "INFO")
    print(f"\n{errors} error(s), {warns} warning(s), {infos} note(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
