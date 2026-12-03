#!/usr/bin/env python3
"""Lint an AI-video prompt against Shotwriter's deterministic rules.

Usage:
    python3 scripts/lint_prompt.py prompt.txt [--duration 10] [--max-words 250]
    cat prompt.txt | python3 scripts/lint_prompt.py - --duration 10

Checks (ERROR fails the run with exit code 1; WARN and INFO are advice):
    ERROR  timed shots overlap, leave gaps, do not start at 0, or miss --duration
    ERROR  @tag used in SHOT/PERFORMANCE/LOCKS/SOUND without declaration in CHARACTERS/ENVIRONMENT/VISUAL LOOK
    WARN   missing required canonical section (GENERAL STYLE, CHARACTERS, ENVIRONMENT, VISUAL LOOK, SHOT n, PERFORMANCE, LOCKS)
    WARN   SHOT count and PERFORMANCE count mismatch, or sections out of canonical order
    WARN   timed shot without END STATE; multishot without cut lock
    WARN   unsanctioned negations; camera/lens/director names; film-stock names outside VISUAL LOOK
    WARN   bare emotion labels / facial-muscle puppetry in SHOT or PERFORMANCE
    WARN   "unretouched skin" wording in video prompt (ages faces under grain/contrast)
    WARN   shot numbers referenced inside PERFORMANCE
    WARN   context leaks ("as above", "previous shot", "scene 3")
    WARN   empty hype buzzwords ("epic", "8K", "masterpiece"); single-shot duration contradicts --duration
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
# anti-impact locks, visual-look grain/blur negatives, and silent/music locks.
NEGATION_OK = re.compile(
    r"(no (?:subtitles?|captions?|on-screen text|text|watermarks?|logos?|"
    r"cloned(?: or duplicated)? elements?|duplicated elements?|"
    r"cgi(?: or render look)?|render look|other cuts?|extra cuts?|drift|"
    r"impact point|(?:film )?grain|(?:motion )?blur|(?:added )?music|score|characters?)"
    r"|without (?:subtitles?|captions?|on-screen text)"
    r"|(?:does|do) not cut"
    r"|(?:is|are) not inherited"
    r"|not inherited"
    r"|not re-described"
    r"|not strikes?)",
    re.I,
)
NEGATION = re.compile(
    r"\b(no|not|never|don'?t|doesn'?t|isn'?t|won'?t|can'?t|without|avoid)\b", re.I
)

# Camera, lens makers and directors (forbidden everywhere).
FORBIDDEN_NAMES = [
    "arri", "alexa", "red komodo", "red raptor", "red v-raptor", "sony venice",
    "sony fx", "canon", "panavision", "cooke", "zeiss", "leica", "imax",
    "gopro", "go pro", "blackmagic", "nolan", "kubrick", "fincher", "spielberg",
    "tarantino", "villeneuve", "wes anderson", "scorsese", "ridley scott",
    "deakins", "lubezki", "michael bay",
]

# Film-stock look names are permitted in VISUAL LOOK only.
FILM_STOCK_NAMES = [
    "kodak", "fujifilm", "fuji eterna", "fuji velvia",
]

# Bare emotion labels and stiff facial-muscle puppetry.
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

EMPTY_HYPE = re.compile(
    r"\b(epic|8k|4k|masterpiece|ultra-realistic|hyperrealistic)\b", re.I
)
UNRETOUCHED_SKIN = re.compile(r"\bunretouched\s+skin(?:\s+texture)?\b", re.I)
AGE_ANCHOR = re.compile(
    r"\b(?:\d{1,2}\s*-?\s*years?\s*old|(?:early|mid|late)?\s*\d0s|around\s+\d{1,2}|"
    r"teen(?:ager)?|adolescent|child|toddler|infant|elderly)\b",
    re.I,
)
SPEED_WORDS = re.compile(r"\b(fast|quickly|slow|slowly|rapid(?:ly)?)\b", re.I)
NEARBY_UNIT = re.compile(r"\b\d+(?:\.\d+)?\s*(?:km/h|m/s|mph|s|sec|seconds?)\b", re.I)

# Match timed shot ranges: "SHOT 1: (0.0–4.0s)" / "SHOT 2: (4.0–7.0s, HARD CUT at 4.0s)"
# as well as "0.0–4.0s — SHOT 1" or "Shot 1 (0-3s):".
STAGE_SHOT_RANGE = re.compile(
    r"^\s*shot\s+\d+\s*:?\s*[\(\[]\s*(\d+(?:\.\d+)?)\s*s?\s*(?:–|—|-|to)\s*(\d+(?:\.\d+)?)\s*s?\b",
    re.I,
)
STAGE_LEAD = re.compile(
    r"^\s*(\d+(?:\.\d+)?)\s*s?\s*(?:–|—|-|to)\s*(\d+(?:\.\d+)?)\s*s\b", re.I
)
SHOT_SINGLE_DURATION = re.compile(
    r"^\s*shot\s+\d+\s*:?\s*[\(\[]\s*(\d+(?:\.\d+)?)\s*s(?:ec|econds?)?\b(?!\s*(?:–|—|-|to)\s*\d)",
    re.I,
)

# Canonical section headings for Shotwriter's 8-section structure.
SECTION_RE = re.compile(
    r"^(GENERAL STYLE|CHARACTERS|ENVIRONMENT|VISUAL LOOK|SHOT\s+(\d+)|PERFORMANCE|LOCKS|SOUND)\s*:",
    re.I,
)

# Asset tags: space-separated numbered uploads (@Image 1, @Video 2, @Audio 1)
# OR contiguous handles (@char_hero, @image1). Never swallows trailing body numbers.
TAG_RE = re.compile(r"@(?:(?:Image|Video|Audio)\s+\d+|[A-Za-z][\w]*)\b")

# Match FOV degrees only when tied to FOV / field of view / lens wording.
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
    m = STAGE_SHOT_RANGE.match(line) or STAGE_LEAD.match(line)
    if m:
        return float(m.group(1)), float(m.group(2))
    return None


def parse_sections(lines):
    """Map every line to its active canonical section."""
    parsed = []  # (line_no, section_key, text)
    sections_seen = []
    current = None
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            parsed.append((i, current, line))
            continue
        m = SECTION_RE.match(stripped)
        if m:
            raw_head = m.group(1).upper()
            key = "SHOT" if raw_head.startswith("SHOT") else raw_head
            current = key
            sections_seen.append((i, key, raw_head))
        parsed.append((i, current, line))
    return parsed, sections_seen


def lint(text, duration, max_words):
    findings = []  # (level, line_no or 0, message)
    lines = text.splitlines()
    parsed_lines, sections_seen = parse_sections(lines)

    def add(level, n, msg):
        findings.append((level, n, msg))

    # ---- canonical 8-section structure & order -----------------------------
    seen_keys = [k for _, k, _ in sections_seen]
    required = ["GENERAL STYLE", "CHARACTERS", "ENVIRONMENT", "VISUAL LOOK", "SHOT", "PERFORMANCE", "LOCKS"]
    for req in required:
        if req not in seen_keys:
            label = "SHOT 1:" if req == "SHOT" else f"{req}:"
            add("WARN", 0, f"missing required section {label}")

    shot_count = sum(1 for k in seen_keys if k == "SHOT")
    perf_count = sum(1 for k in seen_keys if k == "PERFORMANCE")
    if shot_count and perf_count != shot_count:
        add("WARN", 0, f"{shot_count} SHOT section(s) but {perf_count} PERFORMANCE line(s): pair every SHOT n: with PERFORMANCE:")

    # Verify relative order of top-level sections
    order_rank = {
        "GENERAL STYLE": 0,
        "CHARACTERS": 1,
        "ENVIRONMENT": 2,
        "VISUAL LOOK": 3,
        "SHOT": 4,
        "PERFORMANCE": 4,
        "LOCKS": 5,
        "SOUND": 6,
    }
    max_rank = -1
    for line_no, key, raw_head in sections_seen:
        rank = order_rank[key]
        if rank < max_rank:
            add("WARN", line_no, f"{raw_head}: appears out of canonical order (GENERAL STYLE -> CHARACTERS -> ENVIRONMENT -> VISUAL LOOK -> SHOT n/PERFORMANCE -> LOCKS -> SOUND)")
            break
        max_rank = rank

    # ---- timeline math -----------------------------------------------------
    stages = []
    single_shot_durs = []
    for i, line in enumerate(lines, 1):
        parsed = parse_stage(line)
        if parsed:
            stages.append((i, parsed[0], parsed[1]))
        else:
            sm = SHOT_SINGLE_DURATION.match(line)
            if sm:
                single_shot_durs.append((i, float(sm.group(1)), sm.group(0)))

    if stages:
        tol = 0.011  # timecodes are written to at most 2 decimal places
        if abs(stages[0][1]) > tol:
            add("ERROR", stages[0][0], f"first shot starts at {stages[0][1]}s, expected 0")
        for (_, _, prev_end), (n, start, end) in zip(stages, stages[1:]):
            if start - prev_end > tol:
                add("ERROR", n, f"gap: previous shot ends at {prev_end}s, this one starts at {start}s")
            elif prev_end - start > tol:
                add("ERROR", n, f"overlap: previous shot ends at {prev_end}s, this one starts at {start}s")
        for n, start, end in stages:
            if end <= start:
                add("ERROR", n, f"shot ends ({end}s) before it starts ({start}s)")
        if duration is not None and abs(stages[-1][2] - duration) > tol:
            add("ERROR", stages[-1][0],
                f"last shot ends at {stages[-1][2]}s but --duration is {duration}s")
        end_states = len(re.findall(r"END STATE", text))
        if end_states < len(stages):
            add("WARN", 0, f"{len(stages)} timed shot(s) but {end_states} END STATE(s)")
    elif duration is not None:
        if len(single_shot_durs) == 1 and shot_count <= 1:
            line_no, stated, phrase = single_shot_durs[0]
            if abs(stated - duration) > 0.011:
                add("WARN", line_no, f'shot states "{phrase.strip()}" but --duration is {duration}s')
        for i, sec, line in parsed_lines:
            if sec == "PERFORMANCE":
                continue
            for dm in SINGLE_SHOT_DURATION.finditer(line):
                stated = float(dm.group(1))
                if abs(stated - duration) > 0.011:
                    add("WARN", i, f'prompt states "{dm.group(0)}" but --duration is {duration}s')

    non_perf_text = "\n".join(
        line for _, sec, line in parsed_lines if sec != "PERFORMANCE"
    )
    multishot = shot_count > 1 or len(stages) > 1 or re.search(r"\bHARD CUT|SHOT\s+2\b", non_perf_text, re.I) is not None
    if multishot:
        if not re.search(r"(does|do) not cut on its own|cuts only at", text, re.I):
            add("WARN", 0, "cuts are specified but not locked in LOCKS "
                           "(add: cuts only at the stated points, the camera does not cut on its own)")
        if not re.search(r"no drift", text, re.I):
            add("INFO", 0, 'multishot: add "locked FOV with no drift" in LOCKS')

    # ---- tags --------------------------------------------------------------
    decl_text = "\n".join(
        line for _, sec, line in parsed_lines if sec in ("CHARACTERS", "ENVIRONMENT", "VISUAL LOOK")
    )
    body_tag_text = "\n".join(
        line for _, sec, line in parsed_lines if sec in ("SHOT", "PERFORMANCE", "LOCKS", "SOUND", None)
    )
    declared = {t.strip() for t in TAG_RE.findall(decl_text)}
    used_in_body = {t.strip() for t in TAG_RE.findall(body_tag_text)}
    if used_in_body:
        for t in sorted(used_in_body - declared):
            add("ERROR", 0, f"{t} is used in SHOT/PERFORMANCE/LOCKS/SOUND but not declared under CHARACTERS/ENVIRONMENT/VISUAL LOOK")
    if TAG_RE.search(decl_text) and not re.search(
        r"@(?:(?:Image|Video|Audio)\s+\d+|\w+)\s*(?:=|is\b|are\b|—|defines\b|matches\b|wearing\b|carrying\b|holding\b|sets\b)",
        decl_text,
        re.I,
    ):
        # Also allow trailing tags right after their role noun (e.g. "a worn coat @image2" or "alley @image6")
        if not re.search(r"[a-z]{3,}\s+@(?:(?:Image|Video|Audio)\s+\d+|[A-Za-z]\w*)", decl_text, re.I):
            add("INFO", 0, "@tags in CHARACTERS/ENVIRONMENT should state what each tag defines")

    # ---- per-line craft checks ---------------------------------------------
    for i, sec, line in parsed_lines:
        if not line.strip():
            continue
        no_dialogue = QUOTED_SPEECH.sub('""', line)
        scrubbed = NEGATION_OK.sub("", no_dialogue)
        seen_negs = set()
        for mm in NEGATION.finditer(scrubbed):
            word = mm.group(0).lower()
            if word not in seen_negs:
                seen_negs.add(word)
                add("WARN", i, f'negation "{mm.group(0)}": rewrite as the target state '
                               "(unless it is a sanctioned exclusion in LOCKS or VISUAL LOOK)")

        low = no_dialogue.lower()
        for name in FORBIDDEN_NAMES:
            if re.search(rf"\b{re.escape(name)}\b", low):
                add("WARN", i, f'camera/lens/director name "{name}": describe the visual look instead')
        if sec != "VISUAL LOOK":
            for stock in FILM_STOCK_NAMES:
                if re.search(rf"\b{re.escape(stock)}\b", low):
                    add("WARN", i, f'film-stock name "{stock}" belongs inside VISUAL LOOK only')

        if sec == "PERFORMANCE":
            if re.search(r"\bshot\s+\d+\b", no_dialogue, re.I):
                add("WARN", i, 'PERFORMANCE references a shot number: key acting beats by timestamp or dialogue only')
            for am in ACTING_WORDS.finditer(no_dialogue):
                add("WARN", i, f'"{am.group(0)}" in PERFORMANCE: replace bare emotion/muscle cue with intention, physical attitude, and target-directed eye-work')
        else:
            for am in ACTING_WORDS.finditer(no_dialogue):
                add("WARN", i, f'"{am.group(0)}": acting cue belongs in PERFORMANCE (as intention, attitude, and target-directed eye-work)')

        for lk in LEAK.finditer(no_dialogue):
            add("WARN", i, f'context leak "{lk.group(0)}": each prompt is sealed')

        for hype in EMPTY_HYPE.finditer(no_dialogue):
            add("WARN", i, f'empty hype word "{hype.group(0)}": describe concrete medium, light, and surface texture instead')

        if UNRETOUCHED_SKIN.search(no_dialogue):
            add("WARN", i, '"unretouched skin" ages faces under film grain/contrast: remove or use "smooth healthy skin" / "clean natural skin" in CHARACTERS')

        if sec == "CHARACTERS" and TAG_RE.search(no_dialogue) and re.search(r"\bhairline\b", no_dialogue, re.I):
            add("INFO", i, 'avoid calling out "hairline" on a character reference; let the sheet carry it and state apparent age instead')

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

    # ---- age anchor check when LOCKS claims "exact age" -------------------
    chars_text = "\n".join(line for _, sec, line in parsed_lines if sec == "CHARACTERS")
    locks_text = "\n".join(line for _, sec, line in parsed_lines if sec == "LOCKS")
    if re.search(r"\bexact age\b", locks_text, re.I) and not AGE_ANCHOR.search(chars_text):
        add("INFO", 0, 'LOCKS states "exact age" without an apparent age anchor in CHARACTERS (e.g., "in his early 30s")')

    # ---- dialogue ----------------------------------------------------------
    if re.search(r'"[^"]{3,}"', text) and not re.search(r"subtitle|caption|on-screen text", text, re.I):
        add("INFO", 0, "dialogue present: include no subtitles / no on-screen text in LOCKS if the tool burns captions in")

    # ---- length ------------------------------------------------------------
    words = len(text.split())
    if max_words is not None and words > max_words:
        add("INFO", 0, f"{words} words exceeds --max-words {max_words}: trim secondary atmosphere before turns or locks")

    return findings


def main():
    ap = argparse.ArgumentParser(description="Lint an AI-video prompt (Shotwriter canonical 8-section rules).")
    ap.add_argument("path", help="prompt file, or - for stdin")
    ap.add_argument("--duration", type=float, help="generation length in seconds; checks the last shot")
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
