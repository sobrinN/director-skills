# Engine Edge Cases and Diagnostic Patterns

## Contents
- [Segmenting Sequences and Nested Sub-Sequences](#segmenting-sequences-and-nested-sub-sequences)
- [Hard Wall vs. Branching Search Space](#hard-wall-vs-branching-search-space)
- [Stakes-vs-Tactic Inconsistency Test](#stakes-vs-tactic-inconsistency-test)
- [Diagnosing and Fixing Inert Reversals](#diagnosing-and-fixing-inert-reversals)
- [Multi-Reversal Value Shift Trajectories](#multi-reversal-value-shift-trajectories)
- [Eliminating Wheel-Spin Tactics](#eliminating-wheel-spin-tactics)
- [Auditing Screenplay Scenes and Converting Scripts to Prompts](#auditing-screenplay-scenes-and-converting-scripts-to-prompts)

---

## Segmenting Sequences and Nested Sub-Sequences

A **sequence** is not an arbitrary count of shots or pages—it is a functional dramatic unit defined strictly by jeopardy boundaries:

- **Opens:** The exact prompt or beat where a specific obstacle puts a stage/sub-goal (or the whole goal) in jeopardy.
- **Resolves:** The exact prompt or beat where that jeopardy is either overcome or defeats the subject and forces a new path.

### How Nesting Works
When a subject hits a **hard wall** inside a parent sequence, that wall spawns a **nested sub-sequence** with its own local goal, obstacle, tactics, and resolution.

*Example structure:*
- **Parent Sequence (global/stage jeopardy):** Recover the encrypted file from the laptop before the auditor arrives (Prompts 1–7).
  - Prompt 2 hits a **hard wall**: laptop battery is dead and the charger is missing.
  - **Nested Sub-Sequence (local jeopardy):** Obtain a compatible charger from the locked IT closet (Prompts 3–5).
    - Requires its **own reversal + value shift** before Prompt 5 resolves (e.g., breaking into the closet triggers an alert that forces the subject to bluff a night technician—revealing unexpected charm or cold ruthlessness).
  - Prompt 6–7 resumes and resolves the **Parent Sequence**, which still requires its **own reversal + value shift** at the parent scale.

**Audit rule:** Always label the scale (`parent sequence` vs. `nested sub-sequence`). If a nested sub-sequence resolves with zero reversals, it feels like an errand montage and fails the reversal gate.

---

## Hard Wall vs. Branching Search Space

Identify the obstacle's shape before sequencing tactics, because each shape dictates a distinct rhythm:

| Obstacle Shape | Structural Mechanic | Sequencing Pattern |
| :--- | :--- | :--- |
| **Branching Search Space** | Multiple plausible targets, doors, people, or paths under a tight constraint (countdown, patrol sweep, fading light). | Sequence 2–3 probing beats/prompts where each failed tactic visibly eliminates a branch and narrows the remaining space, culminating in a reversal as the truth gap closes. |
| **Hard Wall** | A single impassable barrier blocking progress completely (dead machine, sealed vault, missing credential). | Beat 1 establishes the hard wall; Beat 2 pivots immediately into a nested sub-sequence to defeat or bypass the wall rather than repeatedly striking it. |

---

## Stakes-vs-Tactic Inconsistency Test

Never evaluate a tactic in a vacuum ("Is this what a smart person would do?"). Evaluate it strictly as the product of **Obstacle + Stakes**:

- **Valid escalation:** Stakes make the obstacle non-optional, forcing a specific tactic (e.g., wiping blood off a sleeve before walking past lobby security when the goal is blending into a gala).
- **Invalid mismatch:** Stakes are high enough that the local obstacle stops mattering, yet the beat wastes time addressing it (e.g., pausing to straighten a collar while an armed pursuer enters the hallway).

When auditing a stakes-vs-tactic mismatch, diagnose which of two things is happening:
1. **Sequencing flaw:** The beat breaks urgency—cut it or raise the local obstacle so it truly blocks the goal under those stakes.
2. **Deliberate self-sabotage / character reveal:** The subject chooses the irrational move on purpose—in which case it is a **Value Shift** beat and must be staged visibly so the viewer registers obsession, denial, or hidden motive rather than sloppy writing.

---

## Diagnosing and Fixing Inert Reversals

The single most common failure in both screenplays and video prompt chains is an **inert reversal**: a plot surprise occurs, yet the audience's judgment of every character remains unchanged.

### The Litmus Test
Fill in this sentence for each reversal beat/prompt:
> *"Before Beat `N`, the viewer judged `[Character]` as **`[before-verdict]`**; after Beat `N`, the viewer revises that verdict to **`[after-verdict]`**."*

If you can only describe what happened to the **plot** (*"Before: the door was locked. After: the alarm went off"*), the reversal is **inert**.

### Three Repair Levers for Inert Reversals
1. **Flip the Action's Moral or Competence Signal (`action-flips`):** Make the setback stem directly from the character's own signature move—forcing the viewer to re-read their earlier confidence (e.g., *meticulous planner → overconfident amateur*).
2. **Expose Hidden Agency (`hidden-agency`):** Reveal that an apparently passive bystander, partner, or target engineered the trap or secretly cleared the path—inverting the viewer's verdict on that second character (*helpful clerk → trap-setter*; *hostile rival → secret protector*).
3. **Force an Unexpected Post-Turn Choice:** Keep the plot setback, then add a visible behavioral choice in the same beat (or immediate follow-up beat) that exposes who the subject truly is under sudden defeat (*panicked fugitive → ice-cold strategist* or *devoted ally → self-preserving coward*).

---

## Multi-Reversal Value Shift Trajectories

In longer sequences (6–12+ prompts or multi-scene scripts) containing multiple reversals, audit the **arc of verdicts** as a single trajectory—not isolated beats.

- **✅ Deepening trajectory (each shift adds a new dimension):**
  `polite stranger → resourceful intruder → cornered amateur → unexpectedly compassionate → quietly terrifying`
  Every reversal recontextualizes what came before without erasing it.
- **❌ Random flip-flop (oscillation without depth):**
  `competent → clumsy → competent → clumsy`
  Alternating wins and losses without deepening character insight exhausts the viewer. Fix by ensuring each subsequent reversal exposes a *different axis* of the character (competence → desperation → loyalty → ruthlessness).

---

## Eliminating Wheel-Spin Tactics

A **wheel-spin** occurs when a subject attempts a tactic, fails, and the next beat either repeats the same tactic or tries an unrelated guess without having learned anything visible.

### Quick Audit Check
Ask two questions between every consecutive pair of Tactic beats (`Beat N` → `Beat N+1`):
1. **What visible piece of new information did `Beat N`'s failure return?**
2. **Why would `Beat N+1`'s tactic have been impossible or unchosen *before* `Beat N` failed?**

If Question 2 has no concrete answer, `Beat N` is a wheel-spin. Either cut `Beat N` and jump straight to the informative tactic, or inject a visible clue into the final second of `Beat N` that logically forces `Beat N+1`'s narrowed move.

---

## Auditing Screenplay Scenes and Converting Scripts to Prompts

When a user supplies a screenplay scene, outline, or script file (`.docx`, `.pdf`, Fountain, Final Draft) either for structural auditing or to turn it into video prompts:

1. **Audit dialogue as tactics, not chatter:** In screenplay scenes, spoken lines are tactics aimed at overcoming a social or psychological obstacle. Flag dialogue exchanges where neither character's knowledge changes (verbal wheel-spin).
2. **Expose subtextual reversals visually:** If a screenplay's reversal lands purely through a line of dialogue (*"I've known since Tuesday"*), flag whether it is being delivered as a screenplay rewrite (keep crisp dialogue + physical tell) or converted into video prompts (replace verbal exposition with camera-visible proof—e.g., revealing the framed security photo already sitting on the desk).
3. **Strip unfilmable parentheticals and backstory during prompt conversion:** Convert every audited screenplay beat into pure present-tense visual action, observable props, and causal anchors before passing it to video-prompt generation.
