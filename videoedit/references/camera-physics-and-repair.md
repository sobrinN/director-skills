# Camera, Physics, Swap Optics & Repair Matrix

## Contents
- [Lens Selection Guide (Forms 2 & 3)](#lens-selection-guide-forms-2--3)
- [Form 3 Rebuilt Camera Registers](#form-3-rebuilt-camera-registers)
- [Surface-Aware Physics Library (Forms 1–3)](#surface-aware-physics-library-forms-13)
- [Form 4 Swap Integration Checklist (Occlusion, Grip & Optics)](#form-4-swap-integration-checklist-occlusion-grip--optics)
- [Comprehensive Symptom-to-Fix Repair Pass](#comprehensive-symptom-to-fix-repair-pass)

---

## Lens Selection Guide (Forms 2 & 3)

Specify horizontal FOV in degrees first, focal length in brackets, plus an explicit anti-drift defense (no zoom; size changes come from physical camera travel). In Form 1 and Form 4, **always lock to the driving video's existing FOV and focal behavior**.

| Shot Goal | Recommended Lens | Visual Character & Defense |
| :--- | :--- | :--- |
| **Full-body choreography / 2+ performers** (Default) | `84° (22mm)` classic wide | Expansive depth, foreground bodies large against deep space; defend against both telephoto compression and fisheye barrel warp |
| **Single performer close-follow** | `63° (30mm)` natural wide-standard | Intimate proximity while keeping full limbs and ground contact readable |
| **Upper-body / gesture / dialogue motion** | `47° (50mm)` standard | Natural human perspective, clean facial proportions, gentle background separation |
| **Compressed distant observation** | `29° (80mm)` medium telephoto | Flattened background planes, voyeuristic/cinematic compression; only when feet-to-ground travel is secondary |

---

## Form 3 Rebuilt Camera Registers

Use Form 3 when the driving video's camera is flat/tripod-locked (e.g., phone propped on a shelf) and the user wants dynamic cinematography around the same choreography. Match camera energy to performance energy:

| Performance Energy | Camera Register | Dutch Cant Range | Motivated Movement Pattern |
| :--- | :--- | :--- | :--- |
| **Slow, graceful, emotional** | Gentle handheld | `3–10°` | Floats on slow arcs, breathes with torso rise, settles briefly on held shapes |
| **Everyday action, mid-energy dance** | Heavy shoulder-mounted handheld | `12–25°` | Physically tracks travel, pushes in on weight drops and beats, steps back for wide resets |
| **High-energy dance, combat, sports** | Aggressive shoulder-mounted handheld | `15–45°` | Charges low and fast into impacts, whips laterally between performers with slight human overshoot, dives to hands/feet then tears back wide |
| **Precision geometric / symmetrical choreography** | Locked-off or disciplined slow push | `0°` | Clean axial push or steady dolly respecting symmetry without chaotic shake |

### What Makes a Rebuilt Camera Feel Real (Not AI-Robotic)
- **Motivated by the body**: Tie every push-in, drop, crane-up, and whip directly to a physical beat (a foot stomp, head snap, spin, or weight transfer).
- **Operator footing on the actual surface**: Mention subtle operator weight shifts or skids matching the ground (loose gravel, wet tile, sand).
- **Never orbits in a sterile circle**: Smooth 360° gimbal orbits scream synthetic AI camera. Vary distance, height (ankle-low to above-eye), and lateral position.
- **Anti-stutter clause**: State clearly that camera shake comes from physical shoulder weight—never from dropped frames, choppy shutter, or broken footage.

---

## Surface-Aware Physics Library (Forms 1–3)

Because the driving video was filmed on a different floor (often flat studio hardwood), transplanting that motion without rewriting ground interaction makes bodies look pasted-on. Adapt physics explicitly to the new surface:

| New Ground Surface | Ground Reaction | Body & Footwear Response | Debris / Secondary Cues |
| :--- | :--- | :--- | :--- |
| **Sand / loose pebbles** | Shifts, compresses, and rolls under weight | Ankles micro-roll and correct; heels sink; slight skid on fast pivots | Kicked stones/sand grains scattering behind rapid plants |
| **Wet asphalt / rain-slick tile** | Specular puddle reflections break on impact | Cautious traction, slight micro-slip absorbed through knees | Fine water spray and concentric ripples from footfalls |
| **Tall grass / dirt trail** | Blades flatten and rebound; dry earth scuffs | Weight settles solidly with subtle heel compression | Puffs of dry dust, bent grass catching ankles |
| **Snow / ice** | Packs down into crisp footprints; crust fractures | Wider stance stabilization, slight slide on deceleration | Powder spray lifting off boots and settling quickly |
| **Hard concrete / polished wood** | Unyielding rigid stop | Crisp shock absorption in knees/hips; clean sole contact | Distinct contact shadow right under sole edge; audible scuff (audio-capable models) |

**Universal Secondary Motion Rules**:
- Hair, coats, loose sleeves, chains, and straps **lag a fraction of a beat behind** every direction change and settle after the torso stops.
- **Contact shadows** sit tight beneath every planted foot and lighten realistically when a foot lifts.
- **Cast shadows** travel continuously across uneven ground geometry in strict agreement with the key light direction.

---

## Form 4 Swap Integration Checklist (Occlusion, Grip & Optics)

Before finalizing any Subject or Object Swap prompt, verify all six physical bridges between the replacement asset and the driving video:

1. **Unambiguous Target Lock**: Never say *"replace the cup"* or *"swap the woman"* if more than one exists. Anchor by **position + appearance + interaction** (*"the red paper cup in the center man's left hand"*).
2. **Strip Reference Photo Lighting**: Reference photos are usually shot in flat studio light or mismatched sunlight. Explicitly instruct the model to discard the reference image's lighting, reflections, and background so it adopts the driving video's real light field.
3. **Foreground Occluder Priority**: List the exact things in the driving video that pass *in front of* the target—fingers gripping a bottle, hair falling across a swapped face, a steering wheel, a table edge, or a person walking across the foreground.
4. **Scale & Anchor Reality**:
   - *Object swap*: Match grasp geometry (where thumb and index finger pinch/wrap) and resting plane (flush on table, zero hover gap).
   - *Subject swap*: Anchor feet to the exact floor plane of the driving subject. If the replacement character has different proportions (e.g., bulky armor or shorter stature), state how feet stay grounded while clothing/silhouette adapts cleanly.
5. **Material & Optical Match**:
   - *Specular/reflective surfaces* (chrome, glass, glossy packaging): Must reflect the actual environment colors and light sources of the driving video, not a white studio softbox.
   - *Camera match*: Explicitly match shutter motion blur (streaking during fast hand/body moves), lens depth-of-field blur (going soft when the camera racks focus), chromatic/lens characteristics, and sensor film grain.
6. **Clean Boundary (Zero Collateral Mutation)**: Re-assert that background geometry, camera path, color grade, and all unswapped people remain completely untouched.

---

## Comprehensive Symptom-to-Fix Repair Pass

When iterating after a generation fails, diagnose the exact failure mode, fix the root cause in the prompt, and deliver the complete revised prompt immediately (no pre-prompt check).

### Motion Transfer Failures (Forms 1–3)

| Symptom | Root Cause | Concrete Fix |
| :--- | :--- | :--- |
| **Original face or clothes bleed from driving video** | Weak isolation in Intro Paragraph | Strengthen Intro: state the driving video controls movement/timing *only*, and identity/wardrobe come strictly from the reference image(s) |
| **Performers swap parts mid-clip** | Missing or unlabelled role assignment | Label starting screen positions (`LEFT` / `CENTER` / `RIGHT`), add crossing continuity clause, and enforce *"never swapping at any point"* |
| **Multi-performers look cloned or eerily synchronized** | Missing individuality differentiation | Add Individuality block giving contrasting timing (ahead vs behind the beat), weight, and follow-through |
| **Mouths move/flap with no speech** | Missing/contradicted Mouth Lock | Put verbatim Closed-Mouth `HARD LOCK` in Intro + Critical block; remove ambiguous cues like *"mouths open"* in Acting |
| **Invented, altered, or garbled dialogue** | Missing verbatim script or audio mismatch | Obtain exact transcript from user; list verbatim lines in both Script and Audio blocks; lock non-speakers closed |
| **Extra background people appear** | Weak or generic population lock | State exact total person count and explicitly name the location's likely intruders (sunbathers, pedestrians, crew) |
| **Form 3 camera still copies the driving video's static camera** | Weak camera override in Intro | State explicitly in Intro: *"its camera is ignored completely and the camera here is built fresh"* + write specific body-triggered moves |
| **Form 3 camera feels robotic or orbits in a circle** | Generic camera phrasing | Replace *"dynamic orbiting camera"* with concrete motivated moves tied to body hits, operator footing, and varying distance/height |
| **Bodies look composited / floating** | Surface physics & contact shadows missing | Rewrite Physics for the exact ground material; add grounded contact shadows and directional cast shadows |
| **Motion loops, freezes, or invents extra moves at the end** | Prompt runtime exceeds driving video length | Match runtime strictly to the driving video duration |
| **Motion feels sped up or rushed** | Prompt runtime shorter than driving video | Match runtime strictly to the driving video duration |
| **Choppy, stuttering, or morphing frames** | Missing shutter cadence OR over-long prompt on Wan/MAGI | For long-context models: add real-time 24fps, 180° shutter, and operator-weight shake clause. For Wan/MAGI: trim to Compact Visual-Only and stop describing core motion |
| **Unwanted background music appears** | Incomplete audio suppression or model bias | Restore explicit suppression list (*no music, score, beat, percussion, rhythm track, ambient pad*); for silent models (Wan/MAGI), strip all audio text |
| **Stylized / anime character turns live-action** | Photorealism style prefix left in | Switch to Stylized Style Prefix matching the reference medium and forbid live-action skin/camera texture drift |

### Subject & Object Swap Failures (Form 4)

| Symptom | Root Cause | Concrete Fix |
| :--- | :--- | :--- |
| **Whole scene or background morphs during swap** | Missing Scene Preservation Lock or over-describing the setting | Add explicit Scene Preservation Lock; delete redundant descriptions of untouched background areas |
| **Wrong person or wrong object gets swapped** | Ambiguous target reference | Pinpoint original target by screen side + color/clothing/material + physical holder/anchor |
| **Fingers clip through swapped product / foreground passes behind swapped person** | Missing Occlusion & Grip Lock | Explicitly name every foreground occluder (fingers, thumb wrap, sleeves, passing objects) staying cleanly in front of the replacement |
| **Swapped object looks pasted-on / flatly lit** | Reference studio lighting leaked in | Add *"discard reference image's studio lighting and background"* + specify the driving video's light direction, color temperature, reflections, motion blur, and grain |
| **Swapped object floats or drifts off the hand/table** | Missing trajectory & contact anchor | Lock exact 3D trajectory, velocity, rotation, contact shadow, and resting/grip contact points |
| **Logo or text on swapped product melts or warps** | Over-complex motion blur or loose geometry lock | Explicitly lock exact label/logo geometry and proportions to `{IMG_N}`, keep material rigid, and match shutter blur realistically without distorting graphics |
| **Unswapped people's faces or voices change** | Scope wasn't restricted to target only | State *"every other person's face, wardrobe, expression, and voice in the driving video remain completely unchanged"* |
| **Swapped subject speaks gibberish or loses lip-sync** | Missing Mouth Lock on subject swap | Explicitly apply Closed, Exact Words, or Match the Mouth lock to the swapped subject while locking unswapped cast unchanged |
