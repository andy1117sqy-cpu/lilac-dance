---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-20
status: review
result: done
---
# Lilac Dragon · Motion V6

## Outcome
The complete private review cut is ready. V6 tightens the knee arc, lowers the closing hips by about 5 cm and softens the wrist changes. The skirt follows hip acceleration with a delayed, damped hem. V5 remains intact.

## Files
[Full video](lilac-dragon-motion-v6.mp4) · [Editable scene](lilac-dragon-motion-v6.blend) · [V5/V6 playback](lilac-dragon-motion-comparison-v6.mp4) · [Matched details](lilac-dragon-motion-study-v6.jpg)

## How it was verified
- Checked the [original short](https://youtube.com/shorts/o2rrJ7FDi-g) at matched times, including each frame of the first lift and landing review windows. Rechecked the final correction at matched closing poses. [Projected joint errors](final-rig.log) are means in pixels at 324 × 576, relative to hips or shoulders. During frames 216–244 the knees improved from 18.95 to 16.03 and wrists from 17.96 to 14.01 across 16 samples each. During frames 450–495 the knees improved from 12.73 to 11.05 across nine samples and wrists from 23.45 to 19.86 across 14. Peak wrist turn fell from 57.9° to 42.1° per frame. Drawing tracks are estimates.
- [17 stationary holds](holds.log) showed no measurable horizontal sole drift. Both feet exceeded 1 cm only on frames 439–449. The [corrected knee](checked.log) cleared the floor by 0.55–1.84 mm on frames 456–495. Rerendered frames 446–495 after checking earlier poses and drape against the first V6 export.
- [495 evaluated frames](validation.log) and [three views of 20 poses](views.jpg) showed no detected skirt crossings with the body or shoes. Minimum hem clearance was 2.19 cm. Peak length along a pleat was 1.093× rest. [Direct arm checks](final-rig.log) were clear.
- [Both MP4s decoded](verification.log) at 30 fps for 16.5 seconds with identical V5 audio. Checked [all rendered frames](integrity.log), [headless playback](playback.log) with zero reported drops and [audio timing](sync.log) at three intervals with zero sample lag. No listening test.

## Assumptions and deviations
The motion uses keyed IK and rotation smoothing. The skirt uses coupled springs, length limits and baked corrective shapes. The skirt obscures some leg motion. The low hand still rests higher than in the drawing. Lift ankle error increased from 10.02 to 10.17 px.

The [rig check](v6-rig_check.json) passed with a bone-roll warning. [Asset QA](v6-qa_check.json) flagged separate shells and UV issues. The [garment tool](v6-garment.json) flagged four crouch poses. Its inward rays started on the arm, hand and ankle, at least 47 mm from the nearest skirt surface. [Triangle tests](final-rig.log) found no crossings. I retained the existing rig, separate meshes and materials.

## Open questions and suggested next step
No export blocker. This project remains unregistered. Owner or Claude to resolve registration and independently review the closing silhouette. Worker checks only.
