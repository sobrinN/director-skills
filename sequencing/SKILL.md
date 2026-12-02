---
name: sequencing
description: Sequences dramatic beats, prompt chains, and screenplay scenes using a bespoke five-element engine (Goal, Obstacle, Tactic, Reversal, Value Shift). Use standalone to audit an existing prompt chain, storyboard, outline, or screenplay scene for dramatic strength, map Goal-Obstacle-Tactic-Reversal-Value Shift beats, or write/rewrite screenplay scenes. For generating full AI video prompts (including from vague or flat ideas), shotwriter is the entry point and calls this skill for the dramatic spine and beat order.
---

# Sequencing

Applies screenplay-grade dramatic sequencing to turn rough user ideas into causally driven video prompts, multi-shot prompt sequences, and dramatically tight scenes—or to audit and repair weak ones.

## Role & Composability (Working With Other Skills)

This skill owns **dramatic architecture**: causal ordering, jeopardy, forced tactics, information return, reversals, and audience value shifts.

- **When `shotwriter` (master) is active or the user wants a full generator-ready AI video prompt** (including from a vague or flat clip idea): `shotwriter` is the entry point. Build and validate the five-element dramatic sequence **first**, then pass the beats, visible state changes, and causal anchors into `shotwriter` so it owns camera, optics, lighting, physics, audio, locks, and lint.
- **When used standalone** (auditing a pasted prompt chain/storyboard/script, designing a dramatic beat map or structural prompt outline, or writing screenplay pages): run `AUDIT` or `BUILD` directly and deliver the audit report, `[TAG: ...]` beat blocks, or standard screenplay format.
- **Bespoke definitions:** The five elements below have exact, non-textbook meanings. Apply them strictly as written rather than substituting generic story-structure advice.

---

## The Five-Element Sequencing Engine

Every sequence is a closed causal chain from **jeopardy opening** to **jeopardy resolving**:

> **Goal** → **Obstacle** → **Tactic** → **Reversal** → **Value Shift**

### 1. Goal
The single, unchanging objective the subject is fighting for: resolving something already established (backstory, an earlier sequence, or the prior beat/prompt) as fast as possible.
- **Unchanging anchor:** The major goal never changes, and the subject is never wrong about it—only about tactics.
- **Removal test:** Every beat/prompt must advance or test a causal link toward the goal. If deleting it leaves the causal chain intact, cut it (no ornamental filler shots or orphan scenes).
- **Stakes dictate the move:** Do not test "what the subject ought to do" separately. Obstacle + Stakes make the right tactic non-optional. A move unjustified by the stakes is either flawed sequencing or deliberate self-sabotage—name which.

### 2. Obstacle
A strong circumstance that **jeopardizes** (puts at risk of failing, not merely adds cost to) either one stage (`local` scale) or the entire goal (`global` scale).
- **Two shapes:** A *branching search space* (multiple paths/targets under constraint such as time or surveillance) or a *hard wall* (an impassable block that spawns a nested sub-sequence).
- **Jeopardy test:** Name what is at risk and its scale (`local` | `global`). Without real jeopardy, no tactic is forced and the sequence goes slack.

### 3. Tactic
The visible move the obstacle forces the subject to attempt—a reasonable bet on incomplete knowledge, driven by a **knowledge/truth gap** (what the subject believes vs. what is true).
- **Search under uncertainty:** A failed tactic is not stupidity; it is a plausible probe of a space the subject cannot fully see.
- **Information-return test:** Every failed tactic must visibly return new information that narrows the search space and alters the next move. A failure that teaches nothing is a **wheel-spin** and must be cut or redesigned.

### 4. Reversal
A turn opposite to what the tactic intended. Forms:
1. **Action-flips:** The move made *for* the goal starts working *against* it.
2. **Hidden-agency:** A person, object, or environment treated as neutral or passive is revealed to be actively working for or against the subject (often firing when the truth gap closes).
3. **General turn:** Circumstances invert against the tactic's intent.

- **Sequence boundary:** A sequence spans from when a specific obstacle opens jeopardy on a stage/sub-goal to when that jeopardy resolves (overcome, or defeats the subject and forces a new path).
- **Placement rule:** Every resolved sequence—and every resolving nested sub-sequence—requires **at least one reversal**. A single beat/prompt may escalate, but a resolved sequence with zero reversals fails.

### 5. Value Shift
The revision in the **viewer's verdict on a character**, triggered by a reversal. It occurs in the viewer's mind through visible behavior, choice, or visual reveal—never through exposition.
- **Inert-reversal rule:** A reversal without a concrete `before-verdict → after-verdict` shift is dead weight, regardless of how sharply the plot turns. Fix inert reversals first.
- **Trajectory rule:** Across multiple reversals, verdicts must deepen into a designed portrait (e.g., *composed → resourceful → cornered → ruthless*), not oscillate randomly.

---

## Mode & Output Selection

Route the request cleanly (ask one brief clarifying question only if the goal or mode is genuinely ambiguous):

- **BUILD (from premise, beat brief, or flat sequence):** The user gives a story beat brief, an existing flat idea to structure, or asks for a dramatic **beat sequence** or **screenplay sequence/scene** organized around the five elements. *(If the user asks for a finished, ready-to-paste AI video prompt, route through `shotwriter` as master and supply this spine into it.)*
- **AUDIT (existing sequence or script):** The user provides a multi-beat prompt chain, storyboard, outline, or screenplay scene/sequence (pasted or in a file) and wants structural diagnosis and fixes.

**Output default (standalone):** Deliver **copy-pasteable beat/prompt blocks with concise structural tags** (or pass straight into `shotwriter`'s schema when `shotwriter` is active). Use **standard screenplay format** (caps sluglines, present-tense action, caps character cues, dialogue) only when the user explicitly asks for screenplay/Final Draft pages or provides a screenplay to co-write/rewrite.

---

## BUILD Workflow

Copy and complete this checklist before delivering output:

```markdown
Build Sequence Checklist:
- [ ] Step 1: Extract or clarify the story goal, subject, and opening jeopardy
- [ ] Step 2: Map the five-element spine before writing prose or prompts
- [ ] Step 3: Choose granularity (single multi-beat prompt, multi-prompt sequence, or screenplay beats)
- [ ] Step 4: Translate invisible dramatic mechanics into camera-visible action and causal anchors
- [ ] Step 5: Pass all five Sequence Validation Gates (fix any failure before output)
```

1. **Lock inputs (handle vague prompts without stalling):**
   - If the user provides a **vague prompt or rough clip idea** without a stated story goal (e.g., *"a chef rushing in a chaotic kitchen"*), infer the sharpest concrete Goal and opening Obstacle directly, label the inferred Goal in the output header so the user can swap it, and organize the upgrade cleanly through the five elements.
   - Ask one short question only when the prompt belongs to a larger established script/project whose overarching story goal cannot be inferred.
2. **Map the spine first:** Confirm all five elements—Goal link, Obstacle (+ `local`/`global` scale), forced Tactic(s) with visible info return, ≥1 Reversal (named form), and Value Shift (`before-verdict → after-verdict`).
3. **Choose granularity:**
   - **Single video prompt / micro-arc** ("give me a prompt for a video where..."): compress one tight causal micro-arc (`Goal/Obstacle → Tactic → Reversal + Value Shift`) into one filmable continuous-action beat without overloading the clip (render through `shotwriter` when delivering a full generator-ready video prompt).
   - **Multi-shot sequence request:** assign one causal beat per prompt and chain consecutive prompts via explicit **Causal Anchors**.
   - **Screenplay scene/sequence request:** write visual, behavior-driven beats in clean standard screenplay format.
   See [references/prompt-translation-guide.md](references/prompt-translation-guide.md).
4. **Validate → Fix → Repeat:** Run the [Sequence Validation Gate](#sequence-validation-gate). Revise until every gate passes.
5. **Deliver using the output template below** (when working standalone for beat structure/chains) or hand the validated beats and causal anchors directly to `shotwriter` when building a complete AI video prompt.

### Build Output Template (Default: Prompt Blocks)

````markdown
**Sequence:** <one-line description of jeopardy opening → resolving>
**Story Goal:** <unchanging goal this sequence advances>
**Value Shift Arc:** <before-verdict → after-verdict>

### Prompt 1 — `[TAG: Goal / Obstacle (local|global)]`
- **Role:** <one line: what is at risk or what information returns>
- **Causal Anchor:** <opening state; for Prompt 2+, exact visible carryover from prior prompt>

```text
<Self-contained, copy-pasteable visual prompt describing concrete action, visual evidence of jeopardy/information return, environment, and the visible end-state that triggers the next beat.>
```
````

Allowed tags: `Goal`, `Obstacle (local)`, `Obstacle (global)`, `Tactic`, `Reversal (action-flips | hidden-agency | general) + Value Shift`, standalone `Value Shift` (when split into a follow-up prompt), or `Micro-Sequence` (for a single self-contained video prompt carrying the full arc). When asked for multiple options, vary the **tactic and/or reversal** (changing the value shift), not merely tone or camera style.

---

## AUDIT Workflow

Copy and complete this checklist before delivering feedback:

```markdown
Audit Sequence Checklist:
- [ ] Step 1: Segment prompts or script into sequences (jeopardy-opens → jeopardy-resolves)
- [ ] Step 2: Audit the five-element chain in order (Goal → Value Shift)
- [ ] Step 3: Isolate the single weakest point (prioritize inert reversals)
- [ ] Step 4: Provide three-tier "What If…" rewrites in the user's target format
```

1. **Segment first:** For long prompt chains, outlines, or full scripts, group beats by sequence boundaries (including nested sub-sequences) and audit sequence by sequence. See [references/engine-edge-cases.md](references/engine-edge-cases.md).
2. **Walk the chain in order:**
   - **Goal:** State the sequence goal in one line; run the removal test on every prompt/scene (flag orphans). Ask for the story goal if absent.
   - **Obstacle:** Name what is jeopardized + scale (`local` | `global`); flag slack if nothing is at risk.
   - **Tactic:** Check whether each move is forced by jeopardy, reasonable on current knowledge, and returns visible new information; flag wheel-spins or stakes mismatches.
   - **Reversal:** Identify form and confirm ≥1 per resolved sequence (zero = fail).
   - **Value Shift:** Name `before-verdict → after-verdict` per reversal. Mark **INERT** if missing and promote to top priority. Evaluate multi-reversal trajectory.
3. **Deliver the audit in this exact structure:**

```markdown
SEQUENCE: <one-line identification + prompt/scene range>

CHAIN CHECK
• Goal — <causal link + removal-test verdict; flag any orphan prompts/scenes>
• Obstacle — <what is jeopardized + local/global scale + verdict>
• Tactic — <forced? reasonable guess? returns visible info? flag wheel-spins>
• Reversal — <form + beat/prompt # + ≥1 in resolved sequence? verdict>
• Value Shift — <before-verdict → after-verdict per reversal, or "INERT"; trajectory note>

WEAKEST POINT: <the single failure whose repair recovers the most dramatic power>

WHAT IF…
1. (Minimal fix — preserve user's version) <edit only the weakest point; provide copy-pasteable replacement prompt block(s) or screenplay beat(s)>
2. (Clean fix — rebuild for full engine power) <re-sequenced prompt block(s) or screenplay beat(s) passing all five gates>
3. (Optional — include only if it unlocks a genuinely distinct tactic/reversal) <replacement block(s)>
```

---

## Sequence Validation Gate

Run this gate before finalizing any **BUILD** output or **AUDIT** rewrite. Only deliver once every gate passes:

1. **Zero orphans:** Deleting any prompt or scene breaks the causal chain to the Goal.
2. **Real jeopardy named:** Obstacle states a concrete threat + `local`/`global` scale.
3. **Zero wheel-spins:** Every failed Tactic visibly reveals new information that reshapes the next move.
4. **Reversal present:** Every resolved sequence (and nested sub-sequence) contains ≥1 Reversal.
5. **No inert reversals:** Every Reversal produces an explicit `before-verdict → after-verdict` Value Shift grounded in visible behavior or visual reveal, not narration.

---

## Reference Guides & Examples

- [Prompt Translation & Composability Guide](references/prompt-translation-guide.md): Turning screenplay mechanics into filmable visual cues, single-prompt micro-sequences vs. multi-shot chains, causal anchors, and composing cleanly with companion video-prompt skills.
- [Engine Edge Cases](references/engine-edge-cases.md): Nested sub-sequences, hard walls vs. branching search spaces, stakes-vs-tactic mismatches, inert reversals, multi-reversal trajectories, and auditing scripts alongside prompt lists.
- [Build & Audit Examples](examples/sequence-build-and-audit.md): End-to-end examples covering single video prompt upgrades, multi-shot prompt sequences, prompt-chain auditing, and screenplay scene auditing.

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): beat structures and prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
