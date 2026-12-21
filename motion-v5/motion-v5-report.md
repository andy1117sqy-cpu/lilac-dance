---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-19
status: review
result: done
---
# Lilac Dragon · Motion V5

## Outcome
The full 16.5-second private review cut is ready. V5 adds alternating eye circles, a thumb-up chin point, distinct fist and fan transitions, and the thumb-and-little-finger gesture. The edited action also changes the hip shifts, heel rolls and upper-body turns. Earlier cuts remain intact.

## Files
[Full video](lilac-dragon-motion-v5.mp4) · [Editable scene](lilac-dragon-motion-v5.blend) · [Full V4/V5 comparison](lilac-dragon-motion-comparison-v5.mp4) · [Eight gesture pairs](lilac-dragon-gestures-v5.jpg)

## Method and checks
- I reviewed the [performance](https://youtube.com/shorts/aRAJpiNAYEw) visually and corrected direction and timing for the [body](https://youtube.com/shorts/oDjHoE_O5P4) and [finger](https://youtube.com/shorts/W0aqB6ttkSs) tutorials. I keyed the changes on V4’s weighted 69-bone rig and rebaked the skirt. The [original](https://youtube.com/shorts/o2rrJ7FDi-g) still sets the running time and music. No new motion capture.
- [Reopened all 495 poses](final-check.log). [Targeted contact checks](polished.log) found no flagged limb, costume or tested finger crossings. The minimum fingertip joint margin was 35.7 px. The hem stayed at least 5.09 cm above the floor. Reviewed [18 front and oblique pairs](views.jpg).
- [17 fixed holds](holds.log) showed no measurable horizontal sole drift. Rolls and steps were excluded. The raised foot returned within 1 cm on frame 244. Both feet exceeded 1 cm only on frames 439–449 and landed on 450.
- Compared 24 matched poses with V4 and the drawing, then inspected [rapid changes](window.jpg) frame by frame. [Both videos](verification.log) decoded at 30 fps with 495 timestamps and byte-identical V4 audio. [V5 playback](playback.log) finished headlessly with zero reported drops. [All frames](integrity.log) matched their renders within encoding loss. [Three audio checks](sync.log) found zero lag at 12 kHz. No listening test.

## Assumptions and deviations
I prioritized the tutorial hand shapes and weight shifts. Mean shoulder-relative wrist error against 297 original drawing samples rose from [9.62 px](pose4.log) to [13.00 px](views.log) at 324 × 576. The knee lift is partly hidden by the skirt, the crossed steps are narrower and the closing kneel remains higher. [Tight bends](point.log) still compress the mesh. These checks exclude contacts between adjacent finger bases and do not prove exact motion fidelity.

## Open questions and suggested next step
No export blocker. Worker verification only. This work remains unregistered. Owner or Claude to resolve registration and independently review gesture fidelity and the closing pose.
