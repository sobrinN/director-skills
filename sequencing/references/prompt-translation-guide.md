# Visual Prompt Translation & Composability Guide

## Contents
- [Composing With Companion Video-Prompt Skills](#composing-with-companion-video-prompt-skills)
- [Preventing the Vibe-Collage Failure Mode](#preventing-the-vibe-collage-failure-mode)
- [Externalizing the Five Elements Visually](#externalizing-the-five-elements-visually)
- [Single-Prompt Micro-Sequences vs. Multi-Shot Chains](#single-prompt-micro-sequences-vs-multi-shot-chains)
- [Inter-Prompt Continuity and Causal Anchors](#inter-prompt-continuity-and-causal-anchors)
- [Making Value Shifts Legible Without Dialogue](#making-value-shifts-legible-without-dialogue)

---

## Composing With Companion Video-Prompt Skills

`sequencing` is built to sit inside a multi-skill workflow where other skills control platform-specific syntax (Higgsfield, Kling, Sora, Veo, Runway), camera rigs, lighting presets, or character consistency. Follow a clean division of labor:

1. **Sequence first, style second:** Lock the five-element dramatic spine (`Goal → Obstacle → Tactic → Reversal → Value Shift`) before applying model-specific keywords, aspect ratios, or camera terminology from companion skills.
2. **Respect companion output schemas:** If a companion skill mandates a specific prompt structure (e.g., `[Subject] + [Motion] + [Camera] + [Lighting]` or JSON shot blocks), inject the validated dramatic actions and causal anchors *into* that schema rather than forcing a competing template.
3. **Protect causal clarity from style bloat:** Never let aesthetic adjectives crowd out the physical action, jeopardy cue, or end-state reveal. If a model enforces a short token ceiling, trim atmospheric fluff before trimming the cause-and-effect turn.

---

## Preventing the Vibe-Collage Failure Mode

Without dramatic sequencing, agents turn user video ideas—or already-vague user prompts—into visually polished but dramatically static clips (slow push-ins, moody stares, atmospheric walks). Treat every prompt as a causal link organized by the five elements rather than a mood board:

- **Upgrade vague prompts by anchoring the missing spine:** When a user hands over a flat prompt (e.g., *"a detective walking through neon rain looking stressed"*), keep the user's core visual world, infer the concrete **Goal** (what he must reach/fix right now), introduce visible **Obstacle** jeopardy (`local`/`global`), give him a forced physical **Tactic**, and end on a camera-visible **Reversal + Value Shift**.
- **End every prompt on a visible state change** (an object missing, a light turning red, a door latching, a witness looking up). That end-state becomes the trigger for the next beat.
- **Eliminate zero-jeopardy establishing shots.** Introduce location *through* the obstacle or goal (e.g., show the glass office *because* approaching executives are visible through its walls).

---

## Externalizing the Five Elements Visually

Video models cannot render internal thoughts, backstory summaries, or abstract concepts. Translate every screenplay mechanic into concrete, camera-visible evidence:

| Engine Element | ❌ Unfilmable Prompt Language | ✅ Camera-Visible Translation |
| :--- | :--- | :--- |
| **Goal** | *"She wants to recover the evidence before her career is ruined."* | *"She grips a crumpled printed warrant while staring at the glowing amber server rack behind a biometric glass door."* |
| **Obstacle** | *"Time is running out and security is tight."* | *"A red countdown blinks `00:42` on the keypad while a guard's flashlight beam sweeps across the frosted hallway glass."* |
| **Tactic (with Info Return)** | *"He searches carefully for the missing file, getting frustrated."* | *"He flips through three manila folders on the steel desk; the third folder is empty except for a torn corner stamped with a loading-dock bay number. His eyes lock onto the stamp."* |
| **Reversal** | *"Suddenly he realizes his own plan backfired."* | *"The wet overcoat he draped over the hallway camera slips off its hook, landing squarely on the motion sensor pad; overhead red strobe lights snap on across the corridor."* |
| **Value Shift** | *"The audience now sees she is actually ruthless, not innocent."* | *"Instead of grabbing the unconscious guard's keycard and fleeing, she calmly steps on his outstretched radio until the casing cracks, then smooths her collar and walks toward the vault."* |

---

## Single-Prompt Micro-Sequences vs. Multi-Shot Chains

Match sequence granularity directly to what the user requested:

### 1. Single Video Prompt (`Micro-Sequence`, 5–15 seconds)
When a user asks for **one video prompt** from a rough premise, compress a single clean causal arc into **one continuous camera action** (no teleporting locations or multi-scene leaps that cause video models to hallucinate):
- **Opening seconds (0–3s):** Frame Goal + Obstacle in the same shot (`what the subject wants` + `what immediately threatens it`).
- **Middle seconds (3–6s):** Subject executes one clear physical Tactic.
- **Final seconds (6–10s):** Tactic triggers an immediate visual Reversal + behavioral micro-choice that shifts the viewer's verdict (`Value Shift`).

*Overload guardrail:* Limit a single video prompt to **one location, one tactic, and one reversal**. If the premise requires multiple failed tactics or a nested sub-sequence, split it into a multi-shot prompt sequence.

### 2. Multi-Shot Prompt Sequence (3–8+ prompts)
- **Default rule (1 beat = 1 prompt):** Assign one causal function per prompt—Goal/Obstacle opening, Tactic + visible info return, or Reversal + Value Shift.
- **When to pair Goal + Obstacle in Prompt 1:** Opening prompts land hardest when the subject's target and the immediate jeopardy threatening it share the same frame.
- **When to split Reversal and Value Shift across two prompts:**
  - Keep in **1 prompt** when the reversal is an instant visual reveal whose reaction registers inside the same continuous shot.
  - Split into **2 prompts** (`Reversal` → `Value Shift`) when the viewer needs a dedicated beat to read the character's surprising post-turn choice.

---

## Inter-Prompt Continuity and Causal Anchors

Because multi-shot prompts are often generated independently (or chained via first/last-frame conditioning), missing state carryover breaks dramatic causality. Carry three **Causal Anchor** elements from Prompt `N` into Prompt `N+1`:

1. **Physical Outcome Carryover:** Open Prompt `N+1` from the exact physical state that ended Prompt `N` (e.g., cracked glowing phone screen, torn sleeve, flashing red alarm).
2. **Subject & Wardrobe Consistency:** Repeat compact identifying descriptors across every prompt (e.g., *"the rain-soaked courier in a dark charcoal trench coat, left cuff torn"*).
3. **Spatial & Lighting Lock:** Preserve room geometry and light sources across consecutive prompts in the same space; change lighting only when the sequence itself triggers a physical change (power cut, strobe alarm, stepping outside).

### Handoff Pattern
- **Prompt `N` ends with:** `[Action] → [Visible Result / New Information]`
- **Prompt `N+1` opens with:** `[Exact Result from Prompt N still in frame] → [Subject's Adapted Tactic]`

---

## Making Value Shifts Legible Without Dialogue

Because AI video prompts rely primarily on visual behavior rather than scripted lines, induce the viewer's `before-verdict → after-verdict` revision through **visible contrast**:

1. **Behavioral Choice Under Pressure:** Show what the subject protects, sacrifices, or abandons in the first two seconds after a reversal (e.g., *panicked amateur → cold professional* shown by hands that stop shaking the instant an alarm fires).
2. **Foreground / Background Reframing:** Rack focus or shift framing to expose hidden agency already present in the scene (e.g., shifting from the subject's relieved face in the foreground to the "helpless" bystander pocketing the real key behind them).
3. **Prop Meaning Inversion:** Re-use an object established under a benign assumption so the reversal transforms what it says about its owner.
4. **Reaction Hold:** End reversal prompts with a brief, readable physical beat—a deliberate pause, posture drop, or unbroken stare—so the viewer registers the revised verdict before the cut.
