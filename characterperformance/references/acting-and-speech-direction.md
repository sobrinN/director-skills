# Acting, Pacing, and Speech Direction (3–6 Seconds)

## Contents
- [Why 3–6 Seconds Demands Micro-Choreography](#why-36-seconds-demands-micro-choreography)
- [Speech Pacing and Word Budgets](#speech-pacing-and-word-budgets)
- [Personality to Physical Motion Grammar](#personality-to-physical-motion-grammar)
- [Grounding Face Performance in Acting Tactics (No Facial Muscle Choreography)](#grounding-face-performance-in-acting-tactics-no-facial-muscle-choreography)
- [Eye-Line and Gaze Direction](#eye-line-and-gaze-direction)
- [Body Performance Across the Front and Back Panels](#body-performance-across-the-front-and-back-panels)
- [Speech, Lip-Sync, and Mouth Readability](#speech-lip-sync-and-mouth-readability)
- [Silent and Non-Dialogue Performance](#silent-and-non-dialogue-performance)

---

## Why 3–6 Seconds Demands Micro-Choreography

AI video models perform best in 3–6s clips when every second has one clear physical intention:
- **No cold opens:** Frame 1 must already be mid-breath, mid-turn, or mid-expression. Starting from a frozen neutral stare wastes 1–1.5s and causes stiff "waking up" artifacts.
- **One emotional pivot beats five emotions:** Trying to cram happy → shocked → angry → crying into 4 seconds produces face-morphing soup. Aim for **1 clear turn** in 3–4s, or **2 connected beats plus a settle** in 5–6s.
- **Time-slice beats explicitly:** Anchoring actions to approximate timestamps (`0–1.5s`, `1.5–3.5s`, `3.5–5s`) gives video generators clear temporal structure so reactions land in order instead of blending together.

---

## Speech Pacing and Word Budgets

Natural, intelligible speech runs roughly **2.2–2.8 English words per second** (or **4–5.5 syllables/second** in syllable-timed languages like Korean, Japanese, Spanish, French, or Portuguese), plus ~0.3–0.6s for breath intake and a final settle.

| Duration | Max Beats | English Words | Non-English Syllables | Typical Structure |
| :--- | :--- | :--- | :--- | :--- |
| **3s** | 1–2 | 4–8 words | 10–15 syllables | Mid-breath → crisp line → sharp glance |
| **4s** | 2 | 6–11 words | 15–21 syllables | Setup clause → brief beat → turn/reaction |
| **5s** | 2–3 | 9–14 words | 20–27 syllables | Opening attitude → emotional pivot → landing beat |
| **6s** | 3 | 12–17 words | 24–33 syllables | Setup → beat/pause or escalation → release/settle |

**When a user's line is too long:**
- Never silently drop words—propose a tighter cut that preserves the punchline, OR recommend splitting into two 4–5s shots.
- Account for pauses: a deliberate beat, laugh, gasp, or sigh consumes **0.5–1.0 seconds** (~2–3 words of budget).

---

## Personality to Physical Motion Grammar

Keep head turns within **~15–20 degrees either side of front** during dialogue. This range reveals 3D bone structure and lets light shift across brow, cheekbone, and jaw without breaking character-sheet likeness or hiding the mouth.

| Personality | Head Movement | Posture & Shoulders | Reaction Scale |
| :--- | :--- | :--- | :--- |
| **Timid / Gentle** | Small, soft, hesitant drifts; brief downward glances before lifting eyes | Slightly tucked shoulders, small inward shifts | Subtle, delayed, quick startle |
| **Cool / Controlled** | Slow, minimal, economical; long holds; one crisp micro-turn on the peak | Still, grounded torso; almost all motion lives in eyes and jaw | Understated, dry, surgical timing |
| **Bratty / Chaotic** | Quick, bouncy, rhythmic tilts; snappy turn on emphasis | Loose, expressive shoulders, rhythmic weight shifts | Big, fast, playful exaggeration |
| **Aggressive / Tough** | Chin slightly down, heavy deliberate turns, slight forward lean on the peak | Squared, planted shoulders, forward pressure | Sharp, heavy, unblinking lock |
| **Warm / Open** | Easy, generous turns; gentle nod on key words; slight lean in | Relaxed, open chest, natural breath rise | Soft, inviting, lingering eye contact |
| **Deadpan / Exhausted** | Heavy, minimal tilt; slow blink; tired drop of the chin | Low energy, slight exhale slump | Flat mouth, micro-eye-roll or slow sigh |

Translate personality into concrete movement instead of writing *"she has a cool personality."*

---

## Grounding Face Performance in Acting Tactics (No Facial Muscle Choreography)

Video models cannot render abstract emotional labels (*"looks conflicted"*, *"acts sarcastic"*), and naming isolated facial muscles (*"brows shoot up"*, *"one brow lifts"*, *"smirk"*, *"lips quiver"*) causes lifeless surface mugging. Instead, apply **`acting`** (`acting/SKILL.md`): give the mind behind the face an **active tactic + obstacle + visible gaze target**, paired with grounded posture, breath, and body business:

| Instead of Abstract Label or Facial Puppetry | Write Target-Directed Acting Tactic + Physical Channel |
| :--- | :--- |
| *"looks surprised"* / *"brows shoot up"* | Locks onto the off-camera speaker on a sharp half-inhale, freezes weight over the front foot, checks both of their eyes to verify whether they are serious before answering |
| *"acts sarcastic / amused"* / *"smirk"* | Holds a steady, unhurried gaze past the lens to test whether the listener backs down first; quiet nose-exhale while weight settles onto one hip, hands unbothered |
| *"looks angry"* / *"brows knit"* | Chin lowers slightly while eyes stay locked forward on the listener's eyes, pressing them for an answer; shoulders square and breath stays tight through the chest |
| *"looks sad / vulnerable"* / *"lips quiver"* | Fights to hold a composed, steady gaze on the listener while stealing one brief glance down at their hands, then resets posture on a quiet exhale to keep from cracking |
| *"feels relieved"* | Holds eye contact a half-second past the last word until the listener nods, then drops tension out of the shoulders on an unforced exhale and slow blink |

For **2D anime or 3D stylized animation**, keep the same inner tactic and gaze target—express stylized timing and appeal through silhouette, head rhythm, and body follow-through rather than empty brow/mouth commands.

**Micro-motion checklist (pick 2–3 that fit the shot):**
- Visible inhale before the first word or before a shift in tactic.
- Natural blinking timed to thought shifts or gaze checks (gaze actively engaged on its target, never a frozen stare).
- Secondary inertia: hair strands shifting and settling after a head turn, collar/fabric creasing with shoulder movement, earrings/straps catching slight sway.

---

## Eye-Line and Gaze Direction

Always specify where the character looks; ambiguous gaze causes darting, uncanny eyes. In the extreme close-up panel:
- **Default (in-character):** eyes rest slightly **past the lens**, as if speaking to someone just off camera, shifting briefly during a thought beat and returning.
- **Direct to camera** (presenter, confessional, fourth-wall characters): eyes lock into the lens with natural micro-glances off-axis during pauses.

## Body Performance Across the Front and Back Panels

The face is only part of the character. On the shared timeline, give the body one manner of being and one signature gesture:
- **Manner**: how weight sits (planted, bouncy, one hip out), pace of movement, how the shoulders carry.
- **Signature gesture**: one repeatable habit (a hand to the collar, a head tilt, a finger tap, a prop touch) placed on a specific word or beat.
- **Back view**: the same motion from behind; call out what is visible only from the back (hair swing, shoulder drop, how a cape or jacket hangs and settles).
- Keep hands visible and below the face during speech; the gray-circle head still moves with the speech (nods, small tilts) so the front and face panels stay in sync.

---

## Speech, Lip-Sync, and Mouth Readability

1. **Quote exact dialogue cleanly:** Include the verbatim spoken words in quotes with **no bracketed stage tags** inside the quote (bracketed tags like `[whispers]` can be hallucinated as on-screen text or misread). Put delivery cues outside the quote (*"lowering her voice to a dry murmur..."*).
2. **Enforce visible articulation:**
   - **Closed-lip consonants (`b`, `p`, `m` and language equivalents):** Explicitly note that both lips press completely together for a beat on key bilabial words (name 2–4 specific words from the line) rather than mushing half-open.
   - **Open vowels & jaw motion:** Jaw works naturally with stressed syllables rather than robotic up-and-down flapping.
3. **Keep the mouth unobstructed:** Explicitly prevent hands, hair strands, collars, scarves, microphones, or props from passing in front of the mouth while speaking.
4. **Direct vocal performance (Native Speech mode):**
   - Describe **who the voice belongs to** (age register, pitch, texture—e.g., *"warm raspy baritone"*, *"crisp bright alto"*), **accent/language**, **pace**, and **dynamic curve** (where volume rises, softens, or clips).
   - Specify clean room/scene ambience and state **no background music** (unless the user explicitly requests music), because models default to generic cinematic scores that drown speech.
5. **External Audio Sync mode (optional):**
   - When the user attaches a voice recording or voice video, state clearly that the attached audio is the **sole and complete audio source**, that the character speaks in tight sync with every syllable, and that the generator must add **no extra dialogue, foley, ambience, or music**.

---

## Silent and Non-Dialogue Performance

Not every 3–6s character clip needs dialogue. For silent acting, reaction shots, or physical beats:
- Replace the Speech block with a **Breath & Micro-Action** beat map (gaze discovery → internal shift → physical response).
- Ground the silence with subtle diegetic sound (a quiet breath, fabric rustle, footsteps, cup set down, gentle ambient room tone) and no unwanted music.
- Keep the mouth naturally closed or softly parted on a breath—explicitly specify **no talking and no lip movement** so the model does not hallucinate silent mouth-flapping.
