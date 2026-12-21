---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-19
status: review
result: done
---
# Lilac Dragon · Rig V4

## Outcome
V4 fixes the sharp wrist kinks visible in V3 at frames 88, 311 and 363. The full dance has been rendered for private review. V3 and earlier cuts remain intact.

## Files
[Full video](lilac-dragon-rig-v4.mp4) · [Editable Blender scene](lilac-dragon-rig-v4.blend) · [Synchronized upper-body comparison](lilac-dragon-rig-comparison-v4.mp4) · [Weight map and matched details](lilac-dragon-rig-comparison-v4.png)

## What changed
I inspected the [Art_Maid FBX](sample-base.log) and the [Herta and Silver Wolf PMX samples](samples.log). The FBX shares weights across adjacent joints. Both PMX rigs distribute twist in quarter turns of the total roll. V4 uses three additional bones per arm, retaining the existing midpoint. I separated axial rotation from wrist bend, reweighted the elbow, wrist and knuckles, and matched the outline. No sample mesh was imported into the scene.

## How it was verified
- [Across 495 frames](deltas.log), peak edge length relative to rest fell from 6.18× to 1.55× across 208 wrist edges and from 2.57× to 1.80× across 276 elbow edges. These are selected mesh regions, excluding edges under 2 mm.
- [Reopened the rig](evaluated.log). Normalized body weights match the outline, with at most four influences above 0.001. Targeted arm, body, hair, horn, face, blouse and skirt checks flagged no intersections. [Foot contact](ground.log) and lower-body joint positions matched V3.
- [Both videos decoded](verification.log) at 30 fps over 16.5 seconds. [All V4 frames](integrity.log) were compared with their renders. [Headless playback](playback.log) completed with no reported drops. Audio matched V3 byte for byte and [three timing checks](sync.log) found zero sample lag. No listening test.

## Assumptions and deviations
The sample library guided deformation only. Roll is keyed for this dance. Future poses require editing the helper curves. Three short shoulder corrections clear the skirt and one wrist correction clears the opposite forearm. Wrist positions moved up to 4.3 cm. Some palm orientations differ during fast sweeps and tight elbow bends still compress.

## Open questions and suggested next step
No production blocker. The project remains unregistered. Owner or Claude to resolve registration and independently review the changed gestures. Worker checks only.
