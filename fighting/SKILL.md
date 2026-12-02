---
name: fighting
description: "Fight choreographer for AI prompts: Jeet Kune Do (default, plus Wing Chun), boxing, MMA, and sword fighting. Turns combat into timed beats with limbs/blades, targets, opponent reactions, and a FIGHT STYLE LOCK so fights read as the real discipline instead of generic movie kung fu. Use standalone for fight choreography beats, technique breakdowns, or fixing combat mechanics in an existing prompt. For full AI video prompts of fight scenes, shotwriter is the entry point and calls this skill."
---

# Fighting — Choreography Content for Video Prompts

Supplies fight **content** (beats, techniques, reactions, style lock). It does not own prompt format, camera, lens, light, or acting; `shotwriter` owns those.
- **Run standalone** when the user asks specifically for fight choreography beats, technique/move breakdowns, or fixing combat mechanics in an existing prompt (package as clean beat prose or the handoff block below).
- **For full video prompts**: `shotwriter` is the entry point. Load `shotwriter` as master and pass it the `FIGHT CHOREOGRAPHY` block below so it handles camera, optics, acting, audio, timing, and linting.

## Pick the discipline

| Scene says | Read |
|---|---|
| JKD, Bruce Lee, "intercept", or no style named but a realistic one-on-one street fight | `references/jkd-core.md` + `references/choreography-patterns.md` (default) |
| Wing Chun, Ip Man, sticky hands, wooden dummy | `references/styles/wing-chun.md` |
| Boxing, ring, sparring, gloves | `references/boxing.md` |
| MMA, cage, UFC-style, grappling, ground and pound, takedown, submission | `references/mma.md` |
| Sword, katana, rapier, saber, duel, blade, longsword | `references/sword.md` |
| Named moves (pak sao, stop-kick, lop sao...) | `references/moves-catalog.md` first (alias → snippet) |
| Specific strikes or reaction physics | `references/techniques.md` |

Two disciplines can share one scene (a clash of schools); give each fighter his own lock.

## Workflow

1. **Break down the scene**: fighters, opponents, weapons, location, stakes, duration, winner. Vague input ("a cool fight") → pick a discipline from the table, a simple winner, and 2–4 beats; ask one question only if the winner or discipline would change everything.
2. **Read** the discipline file(s) from the table.
3. **Choreograph in 1–2 s beats**: position → action (limb/weapon, technique, target) → opponent's physical reaction → new position.
4. **Translate to prompt language**: specific limbs and targets, geometry instead of jargon, positive phrasing, timing in seconds.
5. **Check** the universal checklist and the discipline checklist.
6. **Hand off** using the block below.

## Universal checklist

- Define stance by body geometry in the first frame; martial-arts terms never go in the prompt body (the model does not know them, and naming a thing summons the default version).
- Every strike names the limb or blade, trajectory, target, and the opponent's physical reaction. Without a reaction the contact does not read.
- Resolve the fight in 2–4 beats; no more than 4 actions without a pause. Write pauses as states ("settles into stance, motionless").
- State exclusions positively ("every kick stays below belt height"), never as a ban list.
- Put the sound of every impact into the generator's audio line.
- Camera must show what the technique needs (legs in frame for kicks, profile for straight lines, clear blade path for swords). Tell `shotwriter` in CAMERA NOTE.
- End on a visible state (who stands, who is down, where the weapon is).

## Handoff to shotwriter

Deliver one block; shotwriter folds it into ACTION/PHYSICS and puts the lock last:

```text
FIGHT CHOREOGRAPHY
DISCIPLINE: [JKD | Wing Chun | boxing | MMA | sword | mixed]
FIRST FRAME STANCE: [body geometry sentence per fighter]
BEAT 1 (0.0-1.5s): ...
BEAT 2 (1.5-3.0s): ...
CAMERA NOTE: [what must stay visible]
IMPACT SOUNDS: [list]
FIGHT STYLE LOCK: [one sentence, identical wording each time it appears]
```

Fighting never writes facial emotion; `acting` covers how the fighters' minds read (focus, fear, resolve) through targets and tactics.

## Example: translating a beat into a prompt sentence

Weak (generic): “the hero fights off the attacker with martial arts moves”

Strong (JKD: geometry without terminology or prohibitions): “He stands almost side-on, right shoulder and right foot leading, rear heel floating off the ground, weight light on the balls of his feet, lead hand half-extended at shoulder height. The attacker's shoulder just begins to load a wide right swing — and in that exact instant the hero's lead fist is already landing on his chin, one straight line from where it hovered at guard, a short glide-step feeding body weight into it. The attacker's head whips back and he staggers two steps into the dumpster. The hero settles back into the narrow side-on stance and goes completely still.”

---

## Output contract

This skill delivers **text, never files**: fight choreography blocks for the prompt, written in the chat so `shotwriter` (or the user) can paste them into a generator prompt. The agent does not generate videos or images.
