---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-19
status: review
result: partial
---
# Lilac Dragon dance

## Outcome
The [16.5-second dance](lilac-dragon-dance.mp4) and [editable Blender scene](lilac-dragon-dance.blend) are ready for private review. The supplied character performs the full sequence with the original audio. Some gestures and footwork differ from the reference.

## Files
- [Pose sheet](lilac-dragon-poses.jpg) · [Wink](lilac-dragon-wink.png) · [Hop](lilac-dragon-hop.png)
- [Package notes](../source/README.md) · [Animation script](../take.py) · [Rendered frames](final-frames/)

## How it was verified
- Reopened the scene in Blender 5.2.3 and confirmed packed audio. Across 495 frames the [targeted mesh tests](../validation.log) and [clearance checks](../clearance.log) found no flagged intersections in the tested regions. Finger joints stayed at least 53.8 px inside frame. Hip height peaked 10 times in the first 5 seconds.
- [Decoded every frame](../export-check.txt) at 1080 × 1728, 30 fps. [Headless playback](../playback.log) reached 16.50 s with zero reported drops. [Audio correlation](../sync-check.txt) gave zero sample lag in three sections at 12 kHz. No listening test.
- Compared [0–4](../match0.jpg), [4–8](../match1.jpg), [8–12](../match2.jpg) and [12–16.5 s](../match3.jpg) at 5 fps. Inspected consecutive frames for the [shake](../shake.jpg), [cross](../crossing.jpg) and [landing](../landing.jpg).

## Assumptions and deviations from the brief
- Hand-keyed poses and procedural skirt and hair motion. The skirt flares stiffly on the lift and crouch. Turns and steps around 8–11 s are smaller. Some finger shapes and the final hand position differ. Mesh checks use selected regions and exclude some waist contacts. Exhaustive visual clearance and exact choreography are unverified.
- Personal use only. Nothing published.

## Open questions / blockers
1. Can Claude register this work and arrange independent review? The board has no project or task for it. Existing files remain in place.

## Suggested next step
- Review the linked MP4 against the short before acceptance. Earlier renders have different filenames.

## Motion capture glossary and Blender workflow

**This animation used reference-guided keyframing.** I chose the poses and timings from video, solved two-bone arm and leg chains mathematically, smoothed rapid rotations and wrote keys every frame. The script also keyed facial expressions, hair and skirt shapes. I used no captured skeleton, automated pose tracker or Blender Bake Action command. The foot targets move with some turns, so foot sliding remains possible.

**For a future capture pass**

1. **Markerless pose estimation** estimates joint locations from ordinary video without physical markers. Record the whole dancer, including feet, with a fixed camera and a visible sync cue. Preserve timestamps and check mirroring. **Occlusion** occurs when something hides a joint, as when the hands cross. Flag low-visibility landmarks and check a second synchronized angle before filling gaps. [Google Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker?tab=Python) and [MediaPipe landmark definitions](https://chuoling.github.io/mediapipe/solutions/pose).
2. **Skeletal retargeting** transfers motion between rigs with different proportions. **Bone mapping** pairs corresponding joints or chains. Fit a source skeleton to the landmarks, import it alongside a duplicate character in Blender and align units, axes and rest poses. Map pelvis to `Root_M` and the left leg to `Hip_L` → `Knee_L` → `Ankle_L`. Test a left knee lift before transferring the full action. [Epic’s retargeting guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine).
3. **Root motion** carries the whole character across the stage. Estimate floor-relative travel separately for `Main` because hip-centred landmarks alone omit that path. Keep local hip sway and avoid applying travel twice. **Inverse kinematics (IK)** solves joint angles from a target. To prevent **foot sliding**, hold the planted foot target fixed in world space and release it for a step or hop. [Blender IK](https://docs.blender.org/manual/en/2.90/animation/constraints/tracking/ik_solver.html) and [foot planting](https://dev.epicgames.com/documentation/en-us/unreal-engine/fix-foot-sliding-with-ik-retargeter-in-unreal-engine).
4. **Cleanup** repairs tracking jumps, swapped sides and contact errors. Preserve fast wrist accents and knee bounce. **Baking** records the evaluated motion as keys. Keep the editable source, then use Blender’s [Bake Action](https://docs.blender.org/manual/en/3.6/editors/nla/editing.html) on a copy with visual keying and a one-frame step.
5. **Verify capture** by overlaying projected joints on synchronized footage. Record visible-joint error in pixels, planted heel and toe drift in centimetres, and lift, landing and beat offsets in frames. Compare before and after baking with source constraints disabled on the copy. These capture measurements have not been made for this hand-keyed animation.
