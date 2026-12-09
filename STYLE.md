# STYLE.md — "Lore Recap Cartoon" Production Guide

A permanent reference for making long-form narrated lore/recap videos in the style of the reference set in `reference/`. It is written so new characters, worlds and stories can be produced without drifting from the look.

---

## 0. Source material and method

| ID | File | Length | Format |
|---|---|---|---|
| **A** | `Seluruh Kisah DOCTOR DOOM dari Awal Sampai Akhir` | 28:08 | 1280×720, 30 fps, H.264 + AAC |
| **B** | `Semua yang Terjadi di MCU Setelah Endgame, Dirangkum Sebelum Doomsday` | 36:31 | 1280×720, 30 fps, H.264 + AAC |

> ⚠️ **Only two reference videos were in `reference/`.** The brief mentions three. Everything below is drawn from A and B. When the third video is added, check it against §11 (the rulebook) and amend this file.

**Analysis performed:** contact sheets every 20 s across the full runtime of both videos (≈190 frames). Full-resolution stills at A 1:10, A 4:05, A 7:00, B 2:30 and B 10:10. Dense strips at 4–10 fps to study motion: A 0:00–0:08 (intro), A 1:00–1:04, A 4:05–4:08, B 5:00–5:04 and B 36:10–36:31 (outro). ffmpeg scene detection over both videos for cut rhythm. Silence detection on A's narration track. Hex colours below were sampled from real pixels and then corrected by eye, because film grain and vignetting shift the raw samples.

**One-line summary of the style:**
*Flat 2D vector "bobble-head" characters with thick dark outlines and soft airbrushed shading. They stand stiffly in simple, saturated, storybook-flat sets, each held in a 1.5–3 s shot that slowly pushes in. The image is finished with a heavy cinematic layer: vignette, bloom, floating dust and grain. Fast, continuous narration drives everything, and the whole piece reads as a diorama recap told by a friend.*

---

## 1. Character design and proportions

### 1.1 Body plan (the "peg doll")
Every character, from human to robot to god, is built on **one shared rig template**:

| Part | Rule |
|---|---|
| **Total height** | ≈ **3.2 heads** tall (head ≈ 31% of total height). Children/small characters ≈ 2.6 heads. |
| **Head** | Large rounded **rectangle/capsule**: slightly taller than wide (≈ 1 : 1.1), flat-ish top, softly rounded jaw. Never a perfect circle. |
| **Neck** | None visible. The head sits directly on the shoulders and overlaps the collar. |
| **Torso** | Short, narrow, slightly tapered **trapezoid**, about 0.9× head width and ≈1 head tall. Clothing *is* the torso shape (coat, robe, cape). |
| **Arms** | Thin **tubes** of constant width (≈ 0.18 head width), no elbows drawn. They hang slightly away from the body and end in **small rounded mitten hands** (no fingers except for pointing poses, where one finger extends). |
| **Legs** | Two straight parallel tubes, ≈ 1.1 head tall, **separated by a small gap**, no knees. |
| **Feet** | Small dark rounded **oval shoes** pointing slightly outward. |
| **Stance** | Default is **frontal, symmetrical, stiff, arms at sides**: a toy figurine standing on a shelf. 3/4 turns are rare; profile views are almost never used. |

### 1.2 Face
- **Eyes:** two large **white ovals** with a thick outline and a **small solid dark pupil**, placed at the vertical **middle of the head**, spaced ≈ 1 eye-width apart. Pupils shift to direct the gaze (side-eye is a key comedic beat).
- **Eyelids:** drawn as flat skin-coloured shapes that cut across the top of the eye for half-lidded, smug, tired or suspicious looks. Angled lids alone give anger. **Most emotion lives in the lids.**
- **Brows:** short, thick, dark strokes that tilt strongly (`\ /` for anger, `/ \` for worry).
- **Nose:** a small simple hook or button line, often barely there. Never shaded.
- **Mouth:** small. Neutral is a short line or slight smile. Shouting is a wide trapezoid with a **row of square teeth (grid of white rectangles with dark dividers)**, the signature "angry" mouth. Shock is a small open dark "o".
- **Cheeks:** soft **pink/red airbrushed blush** (#d9877a range at ~40% opacity) on most characters, strongest on emotional close-ups (embarrassment, crying).
- **Sweat drop:** a single light-blue teardrop beside the temple = nervous/awkward. Used very often.
- **Tears:** light-blue streams, with a red glowing blush flooding the face for crying.

### 1.3 Hair, costume and identity
- **Hair** is a single solid helmet-like shape, sometimes with a few large chunky clumps or a fringe and no strands. Long hair falls as two flat panels framing the face.
- **Identity is carried by 1–2 iconic costume signifiers**, simplified into big shapes: a horned helmet, a metal mask with a tooth-grid mouth, a hood, a cape with a high collar, a crown, a star-on-chest suit, antennae, an eyepatch. *Read the character from the silhouette alone.*
- **Masks/helmets** replace the face but keep the **same eye positions** so the character can still emote through eye shape and glow.
- **Non-human characters** (robots, aliens, gods, monsters) use the same body template with skin recoloured (purple, green, red, grey metal). There is no anatomical change beyond accessories (horns, wings, antennae).
- **Crowds/generic people:** identical template, varied by palette swap and hair shape; they often stand in a neat row facing the camera.

### 1.4 Line and shading on characters
- **Outline:** near-black warm brown **#1a0e0c → #2a1a14**. Thickness is ≈ **4–5 px at 720p** (≈ 0.6% of frame height) on the outer silhouette and ≈ 2–3 px on interior details (eyes, brows, clothing seams). Lines are uniform-weight vector strokes with round caps and joins, and no tapering.
- **Fill:** flat base colour + **one soft airbrushed shadow** (multiply, ~25–35%) on the side away from the key light and under the head (head-to-body cast shadow), + a **subtle inner glow/rim** on the lit edge. Gradients are soft and wide, never hard cel-shading.
- **Ambient occlusion:** a dark soft gradient where the arms meet the torso and under the hair line.
- **Contact shadow:** a soft dark ellipse under the feet on any floor.

---

## 2. Environment and background design

### 2.1 General construction
- **Flat, frontal, theatre-flat layering**: a backdrop, 1–3 mid layers, and a floor plane. **Everything is drawn straight-on**, with at most a very mild one-point perspective on floors and roads.
- Backgrounds use the **same thick outline** as characters, but are **lower contrast and slightly desaturated/blurred** compared with the characters (≈ 1–2 px Gaussian blur on the far layer in many shots). This creates figure/ground separation.
- Shapes are **geometric and toy-like**: triangle trees, triangle mountains with white snow caps, rectangle buildings with grids of square windows, rounded-rectangle clouds.
- Backgrounds are **sparse**: 3–8 props max. Large areas of empty flat colour or gradient sky are normal.

### 2.2 Recurring set library (build these as reusable kits)
| Set | Description | Used for |
|---|---|---|
| **Cinema** | Dark red curtains, a row of red velvet seats at the bottom, a large glowing screen with **one bold caption word** ("TAMAT", "DIBATALKAN", a film title, "2019 → 2026"). | Chapter openers and meta commentary on the franchise/release |
| **City street** | Row of rectangular apartment buildings in **muted pastel blocks** (brick red, sand, slate blue, peach) with grids of square windows (mix of lit cream and dark slate), grey sidewalk, asphalt road with yellow dashed line. Night variant: indigo buildings with yellow lit windows. | Default "modern world" |
| **Space** | Deep indigo→violet radial gradient, a few tiny white stars, **cartoon planets** (blue/green earth, pink-spotted, orange-banded) at frame edges. | Cosmic scale, multiverse, "a being exists" |
| **Planet top** | Character or object standing on top of a curved globe segment at the bottom of frame, with a sun or halo behind. | Ruler-of-the-world / origin framing |
| **Throne room** | Dark green stone bricks, hanging green pennants, a gold throne with a green inset, diamond-pattern stained-glass windows, brazier torches. | Seat of power, villain HQ |
| **Lab / workshop** | Green or teal brick wall, a control panel with coloured buttons, a lever and a waveform screen, gears in the corners. | Invention, experiments |
| **Office / bureau** | Wood-panel walls, a desk with a green banker's lamp, a large porthole window, an orange-striped wall pipe. | Bureaucracy, organisations |
| **Classroom** | Green chalkboard with a handwritten equation (`x = 9 (4 + 7) − 18`). | "Being smart", rivalry, school days |
| **Campsite** | Striped tents (red, yellow, blue), a covered wagon, triangle pine trees, white-capped mountains, a campfire. Day = bright blue sky; night = indigo with a big pale moon. | Origins, nomadic people |
| **Hospital** | Mint wall tiles, a window with city silhouette, an IV drip, a white bed with a blue blanket. | Injury, aftermath |
| **Village/castle** | Coloured gable houses, a dark green castle with spiky towers, a full moon. | Kingdom/home nation |
| **Alien landscape** | Pink-orange sky, purple rounded rock spires, teal crystal shards, red cratered ground. | Other worlds, quantum realms |
| **Beach / sea** | Cream sand, blue wavy water, a wooden sailing ship. | Travel, exile, treasure |
| **Living room** | Peach patterned wallpaper, a pink curtain, a window, an old CRT TV, a green sofa. | Domestic scenes, epilogue |
| **Abstract emotion BG** | **Radial sunburst stripes** in a single hue (red = anger/shame, pink/white = joy/love, orange = drama), or a soft vignette void. | Reaction close-ups |
| **Paper / document** | Cream lined notebook paper or a sticky note, filling the frame. | Lists, maths, "who's to blame" tables |

### 2.3 Background palette rules
- **Saturated but softened**: mid-value colours, no pure primaries. Sample anchors:
  - Night sky top `#130b39` → mid `#3a3a7a` → horizon `#59619c`
  - Day sky `#7cc3f0` → `#bfe3f7` with white clouds
  - Grass `#5aa83c` (day), `#1f3a22` (night)
  - City blocks: brick `#b8604a`, sand `#e0b98a`, slate `#8fa3b5`, window lit `#f2ead8`, window dark `#4b5a6a`
  - Hospital mint `#7ebcac`, tiles `#6db4a1`
  - Throne/lab green `#2d5a43` → `#1f3d30`
  - Alien pink `#d9567f` → orange `#f08a5d`, spires `#7a3a8c`
- **One dominant hue per set** (green throne room, red cinema, indigo space). The character wardrobe must contrast with it.

---

## 3. "3D" modeling and geometry

**The style is 2D, not 3D.** There is no polygonal modelling, no real perspective camera and no parallax between object faces. The depth is faked through:

1. **Layered flat planes** (background / midground / character / foreground) with **depth blur** on the back plane (and occasionally on an out-of-focus foreground element).
2. **Soft gradient shading** on each shape (airbrushed shadow on one side), which gives a slightly puffy, vinyl-toy volume.
3. **Contact shadows** (soft ellipses) grounding characters and props.
4. **Atmospheric scattering**: floating light particles and haze between planes.
5. **Scale changes** (push-ins) that are mostly applied to the whole frame. Separate per-layer parallax is subtle and occasional.

**Geometry vocabulary:** rounded rectangles, capsules, circles, triangles, and straight-edged polygons. Corners are always slightly rounded (radius ≈ 2–4 px at 720p). There are no organic or anatomical curves and no realistic textures.

**If reproducing in three.js / a 3D tool:** use **orthographic camera + textured planes (cards)** at different z-depths, `MeshBasicMaterial` (unlit) with the shading baked into the art. Add DOF via a postprocessing bokeh pass on the far planes only. Do **not** use real 3D meshes or lighting on characters; they would break the look.

---

## 4. Materials and textures

| Material | Treatment |
|---|---|
| **Skin** | Flat warm tone (`#e1c09c` light, `#976757` medium, `#5b3b2c` dark) + airbrushed shadow + pink blush. No texture. |
| **Cloth** | Flat colour + soft fold shading. Seams are simple interior lines. Capes have a darker lining colour visible at the edges. |
| **Metal (masks, armour, robots)** | Mid grey `#9aa0a4` with a **vertical gradient** (lighter top, darker bottom), a crisp white specular streak or small sparkle, and dark rivet dots. |
| **Gold** | `#ddbb6a` base, `#a8823a` shadow, a white highlight line. Used for thrones, crowns, frames and halos. |
| **Glow materials** (eyes, energy, magic, screens) | Bright core (near-white) + saturated halo (green `#7cff9a`, cyan `#8fe3ff`, magenta `#ff6ad5`) with **additive bloom** spilling onto nearby shapes. |
| **Paper** | Cream `#f1ecde`, faint blue ruled lines, a red margin line, a slight drop shadow. Text is in a handwritten-marker style. |
| **Wood** | Orange-brown flat with a few darker horizontal plank lines. |
| **Brick/stone** | Flat tone with a slightly darker **brick pattern at very low contrast** (≈ 8–12%). |

**Global surface finish (applied to every frame):**
- **Film grain / noise** at low strength (visible in flat areas as fine luminance noise).
- **Floating dust particles**: tiny soft white/cream dots (1–4 px) drifting slowly across many shots, especially dark ones.
- **Heavy vignette**: corners darkened 25–45%, more on night/drama shots.
- **Slight soft-focus/bloom** on highlights, which makes the whole image glow a little.

---

## 5. Lighting and shadows

Lighting is **painted into the 2D art and then sold with compositing**, never simulated.

1. **Key light** is implied top-front or top-side. The shadow side of characters gets a soft multiply gradient. There are no hard cast shadows on walls.
2. **Motivated colour light**: the strongest scenes use a single motivated source that **tints the character**:
   - Campfire → warm orange pool on the ground (`#a9573e` glow ellipse), with the side of the character facing the fire lit orange.
   - Red devil/demon → the character emits a red glow onto the surroundings.
   - Green magic/eyes → green rim light and bloom.
   - Spotlight from above → a cone of light with dust particles inside (used in "box" and stage reveals).
3. **Night scenes**: global blue-violet multiply over the whole set, and characters keep slightly higher brightness so they stay readable.
4. **Rim light**: thin brighter edge on the lit side of characters against dark BGs.
5. **Contact shadows**: always present under feet/objects on the floor plane, as soft dark ellipses at 30–50% opacity.
6. **Vignette + radial falloff** concentrates light on the centre and the subject.
7. **Emotion lighting**: whole-frame tints for beats, such as red wash for anger/shame and a white/pink soft-bloom flash for revelation or love.

---

## 6. Camera angles and movement

### 6.1 Angles
- **Eye level, straight-on, 100% of the time.** No dutch angles, no high/low angles and no over-the-shoulder shots.
- Frontal composition, like a theatre stage or a diorama.

### 6.2 Shot sizes (approximate frequency)
| Size | Share | Use |
|---|---|---|
| **Wide / full** (whole body + set) | ~40% | Establish location; group scenes |
| **Medium** (waist/knees up) | ~30% | Dialogue-equivalent beats |
| **Close-up** (head + shoulders, head fills 40–60% of frame height) | ~25% | Reactions, punchlines, emotion |
| **Insert** (document, screen, object) | ~5–10% | Text gags, evidence, chapter cards |

A common move is **cutting from wide to a close-up of the same pose** in the same set ("cut-in"), which re-frames the punchline without changing the animation.

### 6.3 Movement
- **Constant slow push-in** on almost every shot: scale ≈ **100% → 104–110%** over the shot's length, linear or slightly eased. This is the primary "life" of the frame.
- Occasional **slow lateral drift** (2–4% of frame width) on wides, and a **pull-out** on reveal shots (e.g., a planet zoomed out to show the cosmos).
- **Punch-in**: a fast 1–3 frame scale jump (≈ +15–25%) on a comedic or dramatic hit.
- **Camera shake** only for impacts and explosions: short, 4–8 frames, small amplitude.
- **No handheld, orbit or crane moves**, and no rack focus. DOF is fixed per shot.

---

## 7. Character animation and movement

**Philosophy: "limited animation, maximum economy."** Characters behave like **posed puppets** that hold a pose while the camera and narration carry the time.

- **Holds:** a pose is typically held for the entire 1.5–3 s shot.
- **Blinks:** every 2–4 s per character. The blink is 2–3 frames of half-closed then closed lids, then open.
- **Eye darts:** pupils snap (no tween) to a new direction for side-eye beats.
- **Expression swaps:** brows/lids/mouth swap between preset shapes on a cut or as a 1–2 frame pop, rarely tweened.
- **Talking (rare):** simple 2–3 mouth-shape flap when a character "says" a line. Most of the time characters are silent and the narrator speaks.
- **Gestures:** arm rotates up to point (finger extends), arms cross, hands on hips, both arms raised in despair or celebration. These are a single **pose-to-pose** change with a 3–6 frame ease and a small overshoot.
- **Idle breathing:** very subtle vertical squash/stretch on some characters (1–2%) on a 2–3 s cycle.
- **Shiver/tremble:** 1–2 px jitter for fear or cold.
- **Entrance/exit:** characters and props **pop in** with an elastic scale (0 → 110% → 100% over ~8 frames), sometimes with a **white puff cloud burst** (as in A's intro, where the throne appears on the planet). Characters may also slide in from the frame edge.
- **Effects animation:** laser beams extend from the hand with a bright bloom head. Lightning/cracks spread as branching white-blue lines. Sparkles (4-point stars) twinkle on and off. Smoke is made of round puffs that scale up and fade.
- **Physical comedy** (falling, being blasted) uses a whole-body rotation of the rig, with no deformation.

---

## 8. Scene composition

- **Aspect:** 16:9, **1280×720** (master at 1920×1080 or 3840×2160 and deliver 16:9).
- **Central, symmetrical staging.** A single character stands dead centre. Two characters are placed at ≈ 1/3 and 2/3. Three or more stand in a **line-up** across the width, all facing camera, feet on the same baseline.
- **Feet baseline** at ≈ 85–92% of frame height on wides. On close-ups the head top sits ≈ 10–20% from the top edge.
- **Generous headroom and empty space**. Backgrounds are allowed to be mostly empty sky or wall.
- **Framing devices:** a thought bubble (white cloud with a mini portrait inside), photo cards/Polaroids pinned in frame, a dartboard with a photo, crossed-out portraits (red X), a TV/cinema screen within the frame.
- **Labels:** when a character is introduced, a **lowercase white name label** in a rounded handwritten sans font appears beside the head with a **curved hand-drawn white arrow** pointing to them (e.g., "doctor doom", "scarlet witch", "cassie"). It is placed top-left or top-right of the head, written on over ~6–8 frames and held for the shot.
- **Watermark:** channel name in **white, bold rounded font, lowercase, top-right corner** with a small margin (~2% inset), always on screen at ~90% opacity. *(For new productions use your own channel mark in the same position and treatment, never the reference channel's name.)*
- **Film tag chip:** when referring to a real release, a small **dark rounded rectangle** appears top-left with a clapperboard icon, the bold white title, and a small yellow year pill + "FILM" label.

---

## 9. Visual storytelling

The format is a **narrated recap**. The narrator tells the story and the visuals **illustrate each clause literally and comically**.

1. **One idea per shot.** Each narration phrase (~1 clause, ~2 s) gets its own illustration. If the narrator mentions a place, cut to the place. If they mention a feeling, cut to a close-up with that face.
2. **Literal visual metaphors** turn abstractions into objects:
   - "Rejected/expelled" → a giant stamped card with one red word ("DIKELUARKAN", "DITERIMA").
   - "Not coming back yet / shelved characters" → a cardboard box labelled **"BELUM BALIK"** stuffed with name tags.
   - "Whose fault?" → a notebook-paper two-column table ("KEGAGALAN" | "SALAH SIAPA?") filled with the same name repeated.
   - "Smart" → a chalkboard equation. "Calculations" → a hand-written note with sums.
   - "Multiverse" → several copies of a character standing in front of different planets.
   - "Fame/ego" → a portrait on a dartboard. "Suspects" → Polaroids with red X marks and a "?".
3. **Big single-word text cards** (UPPERCASE, heavy condensed sans, often red on cream or dark on pastel) mark the key beats: "SALAH SIAPA?", "DISELIDIKI", "TIDAK KENAL", "TAMAT?", "DIKEMAS".
4. **Chapter structure through the cinema set:** the video opens and closes chapters on the cinema screen, so the "franchise" becomes a film being watched.
5. **Emotion through close-ups on sunburst backgrounds**, used at each turning point (betrayal, shame, triumph).
6. **Recurring motif props** (the throne, the mask, the box) return later as callbacks. The ending often **returns to an opening image**: A starts and ends on a throne/planet motif, and B ends back at the box and the cinema "TAMAT?".
7. **Tone:** affectionate parody. Grand, tragic lore is shown with deadpan cute figures, and the contrast is the comedy. Villains get the same cuteness as heroes.
8. **Ending:** no explicit end card. The video ends on a teaser question (e.g., "TAMAT?") and a final callback image, then cuts out.

---

## 10. Editing rhythm and transitions

### 10.1 Measured rhythm (ffmpeg scene detection)
| | A (Doom) | B (MCU) |
|---|---|---|
| Median shot length | **2.07 s** | **2.30 s** |
| Mean | 2.62 s | 3.10 s |
| 10th percentile | 1.40 s | 1.30 s |
| 25th percentile | 1.63 s | 1.77 s |
| 75th percentile | 2.77 s | 3.30 s |
| 90th percentile | 4.60 s | 5.77 s |
| Longest hold | ~24 s | ~22 s |

**Rule:** cut every **1.5–3 s** and hold no more than ~5 s except for deliberate "breathing" holds (montage of a box filling, a long reveal). That works out to ≈ **25 cuts per minute**.

### 10.2 Cut types
- **Hard cut: ~95% of transitions.** Cuts land **on the narrator's phrase boundary** (at the start of the next clause), not mid-word.
- **Cut-in on the same pose** (wide → close-up of the same set) for emphasis.
- **Flash/white-out**: a 4–8 frame soft white bloom flash for revelations, magic or time jumps.
- **Fade to black** is very rare and used only at major act breaks.
- **No wipes, no slides, no glitch transitions, no whip pans.**

### 10.3 Audio-driven pacing
- The narration is **continuous** (Indonesian, a single conversational narrator; voice character not analysed, as no transcript was made). Pauses are short: silence gaps of **0.25–0.8 s** occur every ~3–10 s (measured in A). There is no long dead air.
- Visual pops (prop appear, label write-on, punch-in) are timed to the **stressed word** of the sentence.
- Music is a **low, unobtrusive bed** under the voice (mean loudness ≈ −18.5 dB, peaks ≈ −4.7 dB in A). SFX (pops, whooshes, a shimmer for sparkles, impacts) sit on visual events.

---

## 11. The rulebook (consistent rules shared by both videos)

Treat these as **hard constraints**. A frame that breaks one of them is off-style.

1. **2D vector only.** Flat shapes, uniform thick dark-brown outlines, soft airbrushed gradient shading. No photographic textures, no 3D renders, no hand-drawn wobble.
2. **Peg-doll characters**: ≈ 3.2 heads tall, rounded-rectangle head, tube limbs, mitten hands, no neck, big white eyes with small dark pupils, emotion through lids and brows, pink blush.
3. **Frontal, eye-level, centred staging** of every shot. Characters face camera.
4. **One dominant hue per set**, mid-saturation storybook palette, and characters always contrasting with it.
5. **Cinematic finish on every frame**: vignette + bloom + film grain + floating dust particles + depth blur on the background plane.
6. **Constant slow push-in** (4–10% over the shot). The camera never sits fully still.
7. **Limited animation**: hold poses, blink, eye-dart, pop-swap expressions, elastic pop-ins.
8. **Cut every 1.5–3 s** on narration phrase boundaries. Hard cuts are the default.
9. **Narration drives everything**. Each clause gets a literal or comic illustration, and abstract ideas become objects or text cards.
10. **Text language**: lowercase handwritten name labels with curved arrows, UPPERCASE heavy single-word cards for key beats, and a channel bug lowercase top-right.
11. **Motivated colour light** for drama (fire, magic glow, demon red, spotlight), always as a soft glow and never as hard shadows.
12. **Recurring sets and callbacks**: build a small kit of sets and return to them, especially the cinema screen for chapters.

---

## 12. Production spec (for reproduction)

### 12.1 Asset build
- **Tooling:** vector art in Illustrator/Affinity/Figma (or SVG directly). Rig characters as layered SVG/PSD with swappable parts: `head`, `hair`, `eyes_L/R` (white + pupil), `lids_L/R` (6 presets: open, half, closed, angry-angle, sad-angle, smug), `brows` (5 presets), `mouth` (neutral line, smile, o-shock, teeth-shout, frown), `blush`, `torso`, `arm_L/R` (hang, point, cross, hip, raised), `leg_L/R`, `shoes`, plus accessory layers.
- **Canvas:** draw at 1920×1080 (or 2× for push-in headroom, as push-ins up to 110% need ≥10% extra resolution).
- **Outline:** stroke 7 px at 1080p (≈ 4.5 px at 720p), colour `#1e110d`, round caps/joins.
- **Shading:** one multiply layer per shape, a 30% opacity dark gradient, feathered 20–40 px. One screen layer for rim light at 15–25%.

### 12.2 Compositing stack (top → bottom)
1. Channel bug (top-right, white, 90%)
2. Labels / text cards / UI chips
3. Floating dust particles (additive, 20–60 particles, slow drift 5–20 px/s, varying blur)
4. Film grain (overlay, ~4–6%)
5. Vignette (multiply, radial, corners −30 to −45%)
6. Bloom (threshold on highlights, radius ~20–40 px at 1080p, intensity ~0.3)
7. Colour grade (slight lift in blacks toward warm brown, gentle S-curve)
8. Foreground layer (optional, blurred)
9. Characters + contact shadows
10. Midground props
11. Background (Gaussian blur 1–3 px at 1080p, slightly desaturated)

### 12.3 Animation defaults
| Parameter | Value |
|---|---|
| Frame rate | 30 fps |
| Shot length | 45–90 frames typical |
| Push-in | scale 1.00 → 1.06 over the shot, ease in-out sine |
| Pop-in | scale 0 → 1.10 (6 f) → 0.97 (3 f) → 1.00 (3 f) |
| Blink | open → half (1 f) → closed (2 f) → half (1 f) → open, every 60–120 f |
| Pose change | 4–6 f ease-out with 5% overshoot |
| Label write-on | 6–8 f stroke reveal on the arrow, text fades/types in |
| Punch-in | +20% scale in 2 f, hold |
| White flash | opacity 0 → 0.8 → 0 over 6–8 f with bloom |

### 12.4 Typography
- **Name labels:** rounded casual hand-lettered sans, **lowercase**, white, with a subtle dark drop shadow. The curved arrow is in the same white with a hand-drawn arrowhead.
- **Text cards / signs:** heavy **condensed geometric sans**, UPPERCASE. Red `#f9414b` on cream `#f1ecde`, or dark slate on a pastel screen.
- **Notes / paper:** handwritten marker font (italic print), dark slate, with red for emphasis.
- **Watermark:** bold rounded sans, lowercase, white.

### 12.5 Audio
- One conversational narrator, mixed forward (−14 to −16 LUFS integrated for the full mix).
- Quiet instrumental bed (lo-fi / light orchestral), ducked under the voice.
- SFX library: pop, bubble pop, whoosh, sparkle shimmer, laser, thud, crowd "ooh", record scratch (for comedic stops).

---

## 13. Do / Don't

| ✅ Do | ❌ Don't |
|---|---|
| Keep every character on the same body template | Give anyone realistic anatomy, necks, elbows or fingers |
| Put emotion in eyelids, brows and blush | Use detailed mouths or lip-sync for every line |
| Use frontal, centred, eye-level shots | Use dutch angles, low angles or perspective-heavy sets |
| Push in slowly on every shot | Leave a shot completely static or move the camera fast |
| Cut on narration phrase boundaries every ~2 s | Hold a static shot longer than ~5 s without a reason |
| Use one bold word on a card for key beats | Put paragraphs or subtitles on screen |
| Add vignette, bloom, grain and dust to every frame | Ship clean, flat, un-composited vector frames |
| Turn every abstraction into an object or a card | Show the narrator's words with no visual idea |
| Design new characters from 1–2 iconic signifiers | Copy existing copyrighted designs one-to-one, or use the reference channel's watermark |

---

## 14. New-content checklist

Before approving any shot, check that:
- [ ] The character reads in silhouette and follows the 3.2-head peg-doll template.
- [ ] The outline is uniform, dark warm brown, and the same weight as other shots.
- [ ] The set has one dominant hue, and the character contrasts with it.
- [ ] The background is softer/blurred compared with the character.
- [ ] The vignette, bloom, grain and dust layers are present.
- [ ] The camera pushes in slowly, and the shot is 1.5–3 s unless it is a deliberate hold.
- [ ] The cut lands at the start of a narration clause.
- [ ] At least one micro-motion happens in the shot (blink, eye dart, pop, gesture).
- [ ] Any new character introduction has a lowercase label + curved arrow.
- [ ] Key story beats are turned into an object, a document or a one-word card.
