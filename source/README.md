# Reze Dance project: the lilac dragon girl dances "IRIS OUT"

A ready-made 3D anime character, plus links to the dance videos. The task is to make her perform
the "IRIS OUT" Reze Dance as closely to the original as possible. This README sets out what the
owner wants, what is in the package, and what has proved hard so far.

---

## 1. Goal

Make a **16.5 s dance video** in which the lilac dragon girl performs the Reze Dance from the
original short (link below), **at the original speed and in time with its music**.

What the owner cares about, most important first:

1. **The moves match the original.** Every move is there, on time and the same size. Reze's quick
   hand shakes, wrist flicks and finger shapes stay quick and correct (fists, pointing finger,
   hand on head, hand under chin, crossed arms, open "jazz" hands, the V arms in the jump).
2. **The legs never stand still.** Reze keeps shaking her legs slightly but quickly, a constant knee
   bounce of about 2 per second. It makes the dance lively. Include the high knee lift (about 7.5 s),
   the small hop at about 14.7 s and the final crouch.
3. **No clipping and no missing body parts.** In order of priority:
   - arms and sleeves through the body, head or hair;
   - clothing edges (skirt, and coat if worn) through legs or each other;
   - legs through legs;
   - fingertips into the head or hair;
   - gaps at the wrists or shoulders.
4. **Natural secondary motion.** The skirt swings and settles, and the hair swings without jitter
   or stringy ends.
5. **Good presentation.**
   - The camera is close enough to read the hands, and hands are never cut off.
   - Camera cuts fall on still moments, never mid-move.
   - No awkward angles (for example, showing her back during a front-facing move).
6. **Face.** A gentle smile, natural blinks, and a wink that closes over a few frames rather than
   snapping. Avoid strange mouth shapes.

**Character rules:** she is an adult woman and is always fully clothed. The owner prefers the
**sleeveless outfit** (white sleeveless knit blouse plus pleated skirt, no cardigan). It looks
closest to Reze and avoids most sleeve clipping. The cardigan is optional.

**Stage (owner's idea, optional):** a "starlight stage". That means a round glossy dark-blue floor
with glowing rings, a starry sky, soft light beams, and a dotted ring of lights behind her.

---

## 2. Source videos

| What | Link | Notes |
|---|---|---|
| **Original** (the choreography and the music to match) | https://youtube.com/shorts/o2rrJ7FDi-g | Drawn 2D animation, 1080x1920, about 30 fps, 16.5 s. Not mirrored. Use the whole short. |
| Tutorial 1: full body, real person | https://www.youtube.com/shorts/oDjHoE_O5P4 | **Mirrored and slowed to 0.75x.** Flip it horizontally and speed it up by 1/0.75 (ffmpeg `hflip,setpts=PTS*0.75`). Then it runs about **1.63 s ahead** of the original; the offset drifts ±0.15 s between moves. It ends about 0.5 s before the original's final crouch. Faint drawn figures overlap the dancer. |
| Tutorial 2: fingers, upper body | https://www.youtube.com/shorts/W0aqB6ttkSs | **Mirrored and slowed to 0.5x.** Flip it and speed it up 2x. Then it runs about **4.3 s ahead** of the original. Best reference for finger shapes; on-screen emoji show the hand shape for each move. |

The videos and the song are **not included**. Download them yourself, for personal use only.

---

## 3. Package contents

```
model/lilac_dragon.blend   the character (Blender 5.2), rigged, textures packed in. Main file.
model/lilac_dragon.glb     the same character for non-Blender tools (simplified flat colours, see 4.6)
reference/                 the owner's reference pictures of the character (original picture,
                           turnaround, head, horns and ornament, outfit, knit details, expressions)
README.md                  this file
```

---

## 4. Model notes

### 4.1 Scale and pose
- Metres, Z up, facing -Y (Blender's front view).
- About 1.73 m to the horn tips.
- Rest pose: A-pose.

### 4.2 Rig
One armature with 63 bones. `_L` and `_R` mean the character's own left and right.
- **Torso and head:** `Main` (root, moves her over the floor), `Root_M` (hips), `Spine1_M`,
  `Spine2_M`, `Chest_M`, `Neck_M`, `Head_M`.
- **Arms:** `Scapula`, `Shoulder`, `ShoulderPart1` (twist), `Elbow`, `ElbowPart1` (forearm twist),
  `Wrist`.
- **Fingers:** `Thumb/Index/Middle/Ring/PinkyFinger1-3`.
- **Legs:** `Hip`, `HipPart1` (twist), `Knee`, `Ankle`, `Toes`.
- **Other:** `breast`/`breastM` helper bones.

### 4.3 Expressions
These are shape keys: `blink`, `blink_L/R`, `shut`, `shut_L/R`, `sleepy`, `sleepy_L/R`, `smile`,
`grin`, `open`, `pout`, `sad`, `brow_sad`, `brow_up`, `wide`, `look_x`, `look_z` (eye direction).

Closed eyes, the toothy grin and the open mouth are separate small parts, driven by their own keys
(`shut`, `grin`, `open`).

### 4.4 Outfit
The cardigan parts are **in the file but hidden**: `cardigan*`, `band*`, `sleeveL/R*`,
`cuffL/R*`, `braidL*/R*`. Unhide them for the cardigan look.

This file keeps the full body under the clothes, which a dance needs: arms, shoulders and
armpits. It is tuned for the sleeveless outfit. With the cardigan back on, watch the shoulders
under the coat.

### 4.5 Look
Anime cartoon shading, with dark outlines drawn by `*_outline` copies of each part (inverted
hull: they need backface culling, which is on in the .blend).

The hair is many separate locks, and nothing moves on its own yet: there is no cloth or hair
simulation set up in the file.

### 4.6 GLB file
The cartoon shading cannot be stored in GLB. Each material there is a plain colour taken from its
lit and shaded tones, and the outline copies and expression parts are left out. Use the .blend
whenever possible.

---

## 5. What has proved hard (hints)

Lessons from the first attempts. Use them or do better.

- **Tracking a drawn dancer.** Animators cheat limb lengths and draw smeared in-between frames, so
  pose trackers misjudge depth. Typical errors: a raised arm pointing at the camera, false body
  turns, and legs collapsing onto one line for a few frames. The real-person tutorials track much
  better but are a different dancer's take, so check the timing and shapes against the original.
- **Wrists.** Sharp wrist bends make the skin thin out to nothing. Keep wrist bends within a
  natural range and use volume-preserving skinning.
- **Fingers.** Hands near the face need fingertip checks against the head *and* the hair volume,
  not just a check at the palm.
- **Knee bounce.** Smoothing the tracking or "straightening the standing leg" erases the knee
  bounce. Measure the bounce in the result against the original.
- **Skirt.** Simulate it as cloth, not stiff skinning: one strand per pleat, kept outside the legs
  and hands.
- **Hanging parts.** The tassel on the hair ornament swings across her face if nothing stops it.
- **Review every round.** Compare side by side with the original at 4-6 frames per second across
  the whole dance, and frame by frame on fast sections. Do a full-resolution clipping pass before
  calling it done.

---

## 6. Usage limits

- **Personal, non-commercial use only.** The character's body is built on a base model taken from
  game sample files licensed for personal use. Do not publish or redistribute this package or
  anything made from it.
- Videos and music belong to their creators. They are linked, not included.
