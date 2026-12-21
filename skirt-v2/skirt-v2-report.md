---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-19
status: review
result: done
---
# Lilac Dragon · skirt v2

## Outcome
The [revised film](lilac-dragon-skirt-v2.mp4) and [editable Blender scene](lilac-dragon-skirt-v2.blend) preserve the review choreography. The pleats now wrap around the raised knee and settle over the thighs after landing. The [silent comparison](lilac-dragon-skirt-comparison.mp4) and [three matched still pairs](lilac-dragon-skirt-comparison.jpg) show the difference.

## How it was verified
- Reopened both scenes. All 495 samples matched for rig pose matrices, camera transforms and lens settings, light transforms, energy and color, and non-skirt shape values. The review MP4, scene and report retained their original file hashes.
- [Geometry tests](check.log) found zero skirt or outline overlaps with the body, including legs and fingers, and zero nonadjacent mid-surface self-intersections. [Footwear and seam checks](seam.log) covered 38 footwear parts. No footwear hits. Minimum floor clearance was 5.38 cm. Maximum seam distance to the waistband surface was 0.95 mm.
- Peak waist-to-hem length increase over rest fell from 64.7% to 14.1%. Over the final 15 frames, maximum hem movement per frame in hip coordinates fell from 7.66 to 0.81 mm. Matched [front](straight.jpg) and [oblique](oblique.jpg) samples cover the lift, turn, crossings, hop and crouch. Checked consecutive frames through the [lift](lift-check.jpg), [turn](turn-check.jpg) and [landing](landing-check.jpg). No obvious tearing or single-frame jumps in these samples.
- [Both files decoded](media-check.txt) with 495 frames at 30 fps over 16.50 s. The main film is 1080 × 1728. [Headless playback](playback.log) exited normally with zero reported drops. Encoded AAC matched the baseline byte for byte.

## Assumptions and deviations
The separate double-layer outline must follow all 24 pleats. I used a damped, collision-corrected hybrid baked to paired shape keys to keep those layers aligned. [Rebuild notes](rebuild.md) cover editing and reproduction. The bake follows this action and needs updating for different choreography. Some stretch remains in deep bends. Body motion, including existing footwork differences, was intentionally preserved.

## Open questions and next step
No production blocker. Personal use only. The workspace still has no registered project for this task. Claude’s independent review and acceptance remain pending.
