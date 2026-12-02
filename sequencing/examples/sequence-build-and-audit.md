# Sequence Build and Audit Examples

## Contents
- [Example 1: Single Video Prompt Upgrade (Rough Idea to Micro-Sequence)](#example-1-single-video-prompt-upgrade-rough-idea-to-micro-sequence)
- [Example 2: Multi-Shot Prompt Sequence (BUILD Mode)](#example-2-multi-shot-prompt-sequence-build-mode)
- [Example 3: Prompt Sequence Audit and 3-Tier Fix (AUDIT Mode)](#example-3-prompt-sequence-audit-and-3-tier-fix-audit-mode)
- [Example 4: Screenplay Scene Audit and Rewrite (AUDIT Mode)](#example-4-screenplay-scene-audit-and-rewrite-audit-mode)

---

## Example 1: Single Video Prompt Upgrade (Rough Idea to Micro-Sequence)

### User Input
> "Write me a video prompt of a guy trying to sneak past a security guard at night in a museum."

### Why a Typical Agent Prompt Fails (Without `sequencing`)
> *"Cinematic tracking shot of a man in a dark jacket sneaking through a dimly lit museum gallery at night as a security guard walks past with a flashlight, suspenseful atmosphere, moody lighting."*
> — **Failure:** Pure vibe shot. No concrete goal, no forced tactic with info return, zero reversal, zero value shift.

### Compliant Output (With `sequencing` — Ready to Compose With Any Video-Model Skill)

**Sequence:** Thief attempts to slip past a patrolling guard to reach an unguarded display case—only to trigger a reversal that exposes who the guard really is.
**Story Goal:** Steal the sealed ledger from the east gallery before the midnight lock-down.
**Value Shift Arc:** Guard: *oblivious night watchman → hidden accomplice* | Thief: *solo infiltrator → indebted pawn*

### Prompt 1 — `[TAG: Micro-Sequence (Goal / Obstacle (local) → Tactic → Reversal (hidden-agency) + Value Shift)]`
- **Role:** Compresses one full causal turn into a single continuous 10-second shot: local jeopardy forces a distraction tactic, which flips via hidden agency and re-frames the guard.
- **Causal Anchor:** Continuous single take inside a shadowy marble museum gallery at night; warm amber display light vs. sweeping cold flashlight beam.

```text
Continuous medium tracking shot through a dimly lit marble museum gallery at night. A man in a dark wool coat crouches behind a stone plinth, eyes locked on an illuminated glass pedestal holding a red-waxed ledger ten meters away as a security guard's bright flashlight beam sweeps closer across the floor. Forced to draw the guard off his path, the man gently rolls a brass coin across the marble into the far left archway; the sharp clink echoes through the hall. The guard halts mid-step, aims his beam straight at the rolling coin—then without looking toward the plinth, casually reaches behind his back to key his radio off and nudges the velvet stanchion rope aside with his boot, clearing a clean lane straight to the glass pedestal before slowly turning away toward the archway.
```

---

## Example 2: Multi-Shot Prompt Sequence (BUILD Mode)

### User Input
> "Sequence a 5-prompt AI video clip: an undercover courier has two minutes to swap an encrypted brass USB drive on a CEO's glass desk before the board walks in. Story goal: leak the falsified safety ledger before the merger closes."

### Compliant Skill Output

**Sequence:** Undercover courier attempts to swap the encrypted drive on the CEO's glass desk before the board enters—only to discover the CEO planted a trap.
**Story Goal:** Leak the falsified safety ledger before the merger closes.
**Value Shift Arc:** Courier: *ice-cold professional → exposed amateur → fearless improviser* | CEO: *absent corporate target → hidden trap-setter*

### Prompt 1 — `[TAG: Goal / Obstacle (local)]`
- **Role:** Establishes the swap target on the desk and the local jeopardy (approaching board members + full corridor visibility) threatening the swap stage.
- **Causal Anchor:** Opening state — courier in slate wool coat holding an identical decoy brass USB drive inside a sunlit glass-walled executive office.

```text
Medium tracking shot inside a minimalist glass-walled executive office bathed in cool morning light. A composed woman in a tailored slate wool coat stands beside a gleaming black glass desk, gripping a dull brass USB drive in her right palm while eyeing an identical brass drive plugged into a laptop dock. Through the floor-to-ceiling glass wall behind her, four executives step out of a brass elevator down the hall, walking steadily toward the office door. Slow push-in as she steps toward the desk, checking her wristwatch reading 08:58.
```

### Prompt 2 — `[TAG: Tactic]`
- **Role:** Forced reasonable bet (quick swap while the hall is distant); failure returns new information (the drive is physically tethered by a micro-cable alarm).
- **Causal Anchor:** Same slate-coated courier beside the black glass desk, holding the decoy brass drive, executives visible walking closer in the background hallway.

```text
Tight close-up on the black glass desk surface in cool morning light. The woman in the slate wool coat reaches smoothly with her left hand to unplug the brass USB drive from the laptop dock, her decoy drive poised in her right hand. As the drive slides halfway out, a hairline red tension wire snaps taut from its rear collar to a recessed desk sensor, and a silent amber warning LED begins pulsing on the dock. Her fingers freeze instantly, eyes flicking from the pulsing amber LED toward the blurred executives nearing the glass door.
```

### Prompt 3 — `[TAG: Tactic]`
- **Role:** Adapted move shaped by returned info (cannot yank the wire; plugs decoy into the opposite port to clone locally). Returns info: transfer hits a biometric prompt she cannot pass.
- **Causal Anchor:** Courier's left hand gently re-seating the tethered brass drive until the amber LED stops pulsing; executives halfway down the glass corridor.

```text
Over-the-shoulder shot from behind the woman in the slate wool coat at the black glass desk. She carefully eases the tethered brass drive back into the dock; the pulsing amber LED steadies to solid green. Without lifting her eyes from the corridor glass—where the lead executive raises a hand toward the door handle—she plugs her decoy brass drive into the laptop's opposite port and hits enter. A harsh white dialogue box flashes across the screen: "ADMIN BIOMETRIC REQUIRED." Her jaw tightens; the office door latch clicks behind her.
```

### Prompt 4 — `[TAG: Reversal (hidden-agency) + Value Shift]`
- **Role:** Hidden-agency reversal—the biometric prompt pings the CEO's watch outside, revealing the tethered drive was bait. Shifts verdicts on CEO (*passive target → trap-setter*) and courier (*in control → caught*).
- **Causal Anchor:** Screen displaying "ADMIN BIOMETRIC REQUIRED" with both drives plugged in; glass office door opening behind the courier.

```text
Rack-focus shot across the black glass desk toward the opening glass door. In the foreground, the laptop still glows with "ADMIN BIOMETRIC REQUIRED" and both brass drives seated in the dock. In the background, the silver-haired CEO pauses at the open doorway, raising his wrist as his smartwatch flashes the exact matching red security alert. The other executives stop behind him in confusion, but the CEO's expression does not flicker—only a faint, knowing smile as he steps inside and lets the heavy glass door swing shut behind him, sealing the room.
```

### Prompt 5 — `[TAG: Value Shift]`
- **Role:** Deepens the courier's verdict (*caught amateur → fearless improviser*) through a wordless physical choice: she deliberately yanks the tethered drive so the building audit alarm auto-projects the falsified ledger onto the glass conference wall in front of the board.
- **Causal Anchor:** CEO standing inside the closed glass door with a knowing smile, board members watching through the glass wall, both brass drives still seated in the laptop dock.

```text
Medium close-up of the woman in the slate wool coat facing the silver-haired CEO across the black glass desk, the executives watching silently through the exterior glass wall. For one beat she looks trapped—then her shoulders drop into total calm. Maintaining unbroken eye contact with the CEO, she deliberately yanks the tethered brass drive straight out of the dock, snapping the hairline red wire. Red ceiling strobes ignite across the office as the laptop auto-projects the falsified safety ledger onto the wall-sized conference screen behind the CEO; his knowing smile vanishes as the board members outside press closer to the glass.
```

---

## Example 3: Prompt Sequence Audit and 3-Tier Fix (AUDIT Mode)

### User Input
> "Audit this 4-prompt sequence. Story goal: a diver must retrieve a sunken black box from a flooded wreck before the hull collapses."
>
> 1. *Wide underwater shot of a rusted cargo ship wreck on the ocean floor, sunbeams piercing dark blue water, schools of silver fish gliding past.*
> 2. *Diver swims down a dark flooded corridor with a flashlight, checking a locked cabin door—it won't budge.*
> 3. *Diver swims to another cabin door down the hall and pulls on the handle—it also won't budge.*
> 4. *A metal beam suddenly breaks from the ceiling and crashes across the hallway behind the diver, blocking the exit as bubbles erupt.*

### Compliant Skill Output

SEQUENCE: Underwater wreck retrieval attempt (Prompts 1–4).

CHAIN CHECK
• Goal — Weak. Story goal (retrieve black box before hull collapse) is invisible in all four prompts. Prompt 1 fails the removal test (pure establishing atmosphere; cutting it leaves causality intact).
• Obstacle — Slack until Prompt 4. Prompts 2–3 show friction (locked doors) with no active jeopardy threatening a stage or the goal; hull collapse never appears until the end. Scale undefined.
• Tactic — Fails (wheel-spin). Prompt 2 pulls a locked door and learns nothing; Prompt 3 repeats the exact move and learns nothing.
• Reversal — Present only as coincidence in Prompt 4 (`general` turn: beam drops); not triggered by an active tactic.
• Value Shift — **INERT**. Prompt 4 creates a plot hazard without revising the viewer's verdict on the diver (`generic diver → generic diver in trouble`).

WEAKEST POINT: Inert reversal in Prompt 4 (compounded by wheel-spin Prompts 1–3). Making the diver's own pry trigger the collapse—and forcing a revealing choice—recovers the sequence.

WHAT IF…
1. (Minimal fix — preserve existing prompts) Replace Prompt 4 so the diver's own pry drops the ceiling beam (`action-flips`) and shifts the viewer's verdict (*methodical technician → dangerously obsessed*) when he lunges deeper inside instead of escaping.

### Prompt 4 (Replacement) — `[TAG: Reversal (action-flips) + Value Shift]`
- **Role:** Turns the diver's forceful pry against him and shifts verdict (*cautious diver → recklessly obsessed*) through his choice to swim inward instead of exiting.
- **Causal Anchor:** Diver in dark flooded corridor wedging a pry bar into a rusted cabin doorframe, silt drifting in the headlamp beam.

```text
Close-to-medium underwater shot inside the dark flooded ship corridor. The diver braces both boots against the bulkhead and wrenches a steel pry bar into the rusted doorframe. The door pops ajar—revealing a blinking orange black-box beacon inside—just as the violent jolt shears an overhead support beam loose. Silt explodes across the frame as the heavy girder slams down behind the diver, leaving only a shrinking two-foot gap back to open water. The diver glances back at the narrowing exit, then without hesitation kicks forward through the cabin doorway toward the blinking orange beacon as the corridor collapses behind him.
```

2. (Clean fix — rebuild for full engine power) Cut the orphan establishing shot, introduce global jeopardy immediately, inject narrowing info in Prompt 2, adapt in Prompt 3, and land an `action-flips` reversal + Value Shift in Prompt 4.

### Prompt 1 — `[TAG: Goal / Obstacle (global)]`
- **Role:** Establishes target (blinking sonar ping) and global jeopardy (hull rivets shearing, cracking ceiling beam).
- **Causal Anchor:** Opening state — diver suspended in a tilted flooded steel corridor, green sonar slate glowing on his forearm.

```text
Medium tracking shot inside a tilted, flooded steel corridor of a sunken cargo ship, lit by the diver's helmet lamp and a green sonar slate on his forearm pulsing a target 15 meters ahead. Overhead, two rusted hull rivets shear off in sharp streams of bubbles as a jagged crack widens across the ceiling beam, raining dark silt into the light. The diver checks his red air gauge at 30 bar and kicks hard toward the pulsing target.
```

### Prompt 2 — `[TAG: Tactic]`
- **Role:** Forced probe of the hatch matching the sonar ping; failure returns crucial visible info (wheel shears off, but an orange beacon pulses behind a cracked porthole two meters left).
- **Causal Anchor:** Diver kicking down the silt-raining corridor, cracked ceiling sagging overhead.

```text
Close-up underwater shot at a rusted watertight hatch as silt drifts past the helmet lamp. The diver grips the corroded wheel with both gloved hands and heaves—the rusted spindle shears cleanly off in his palm without opening the latch. Recoiling, his headlamp sweeps left across the adjoining bulkhead, catching a faint rhythmic orange strobe pulsing behind a fractured circular porthole two meters down the wall. His mask turns sharply toward the strobe.
```

### Prompt 3 — `[TAG: Tactic]`
- **Role:** Adapted move driven by the leaked strobe—smashes the fractured porthole glass with the heavy steel pommel of his dive knife to reach the black box.
- **Causal Anchor:** Diver dropping the sheared wheel handle, swimming two meters left to the fractured porthole glowing softly orange.

```text
Tight side-angle underwater shot as the diver braces beside the fractured circular porthole glowing orange from within. Driving the steel pommel of his dive knife against the spiderwebbed glass, he strikes once, then twice. On the second blow, the glass collapses inward into the dark cabin, exposing a scarred orange black-box casing wedged just inside arm's reach. A low-frequency shudder ripples the suspended silt around his mask.
```

### Prompt 4 — `[TAG: Reversal (action-flips) + Value Shift]`
- **Role:** Action-flips reversal—shattering the porthole vents a trapped air pocket whose shockwave drops the cracked girder across his exit. Value Shift: *by-the-book salvage diver → man willing to trade his exit and air for what is on that box*.
- **Causal Anchor:** Shattered circular porthole with the scarred orange black-box casing inches inside; overhead beam vibrating violently.

```text
Dynamic medium underwater shot as a violent torrent of trapped air blasts outward from the shattered porthole, hurling the diver backward as the shockwave rips the cracked ceiling girder free behind him. The steel beam crashes across the corridor exit, leaving only a shrinking gap in billowing silt. Instead of kicking toward the closing exit, the diver grabs the jagged porthole rim, wrenches himself forward to clamp both hands around the orange black box, and pulls it tight to his chest as the exit seals completely behind him in darkness.
```

---

## Example 4: Screenplay Scene Audit and Rewrite (AUDIT Mode)

### User Input
> "Audit this screenplay scene. Story goal: Marcus must get the buyer to sign the emergency buyout before 5 PM or his family's plant goes into foreclosure."
>
> ```text
> INT. BUYER'S OFFICE - DAY
>
> MARCUS enters holding a leather portfolio. He smells of grease from the factory floor.
>
> MARCUS
> Thanks for seeing me. Here are the Q3 numbers.
>
> BUYER
> (barely glancing up)
> I'm passing. The deal's dead.
>
> MARCUS
> Please, you haven't even read page two.
>
> BUYER
> Security will walk you out.
> ```

### Compliant Skill Output

SEQUENCE: Buyout pitch in Buyer's office (single scene).

CHAIN CHECK
• Goal — Passes causal link (securing the signature directly advances the foreclosure goal).
• Obstacle — Present (`global` scale: Buyer's refusal kills the buyout), but resolves instantly without forcing a search or tactic shift.
• Tactic — Weak (wheel-spin). Marcus hands over numbers, gets rejected, then pleads without learning anything new or adapting his move.
• Reversal — Missing (`0` reversals in a resolved sequence → fail).
• Value Shift — **INERT / ABSENT**. Neither Marcus nor the Buyer changes in the audience's eyes (*desperate seller stays desperate; cold buyer stays cold*).

WEAKEST POINT: Missing reversal + zero value shift. The Buyer simply says "no" instead of flipping Marcus's own move—or exposing hidden agency.

WHAT IF…
1. (Minimal fix — preserve user's setup) Keep the exact office beat, but add a `hidden-agency` reversal triggered by Marcus's factory grease—revealing the Buyer isn't rejecting the plant, he already bought the foreclosure debt at a discount (`cold skeptic → predatory vulture`), which forces Marcus's instant shift (`pleading son → ruthless opponent`).

```text
INT. BUYER'S OFFICE - DAY

MARCUS sets a scuffed leather portfolio on the polished walnut desk. Dark machine grease smears the corner of the folder.

MARCUS
Line three cleared safety inspection an hour ago. Page two shows the revised margin—

The BUYER doesn't touch the folder. He reaches past it with a silver letter opener and neatly slides a white linen napkin under the grease smear.

BUYER
You drove straight from Line Three. Which means nobody told you First National sold the default note at two o'clock.

Marcus freezes. His eyes drop to the Buyer's desk calendar—5:00 PM circled in red ink. Not a meeting. A deadline.

BUYER (CONT'D)
I don't buy factories at market, Marcus. I buy them at 5:01.

Marcus's apologetic posture vanishes. Calmly, he lifts the leather portfolio—and flips the Buyer's own silver letter opener across the desk to pin a folded OSHA whistleblower filing on top of the clean napkin.

MARCUS
Then you're buying a federal injunction at 5:02. Read page two.
```
