---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-19
status: review
result: partial
---
# Lilac Dragon · Motion V3

## Outcome
The complete 16.5-second redo is rendered for private review. The [handoff](../source/README.md) identifies the unmirrored IRIS OUT short as the master. All three references were accessible. The two mirrored tutorials informed gestures and footwork after timing correction. No separate rabbit-dance source was listed.

## Files
- [Full MP4](lilac-dragon-motion-v3.mp4) · [Editable scene](lilac-dragon-motion-v3.blend) · [Synchronized source, V2 and V3](lilac-dragon-motion-comparison-v3.mp4)
- [Gestures and lift](lilac-dragon-motion-gestures-v3.jpg) · [Cross, landing and finish](lilac-dragon-motion-contacts-v3.jpg)

## How it was verified
- Reopened the scene. [Targeted mesh checks](qa.log) and [skirt checks](final-qa.log) across 495 frames found no flagged intersections. Minimum finger-joint margin was 39 px. Hem clearance was at least 5.09 cm. Reviewed 15 front and oblique pairs.
- [Contact tests](contacts.log) found no measurable horizontal drift during 17 fixed holds. Pivots and steps were excluded. The lifted foot returned within 1 cm on frame 244. [Both soles](ground.log) exceeded 1 cm only on frames 439–449. Both landed on 450.
- Reviewed synchronized frames at 5 fps, fast passages frame by frame and selected full-resolution details. Mean shoulder-relative wrist error across 297 tracked samples fell from [26.5](v2-pose.log) to [9.6](views.log) pixels at 324 × 576. This measures the 2D fit to the guiding tracks.
- [Both videos](media.log) decoded at 30 fps with 495 timestamps. [V3](integrity.log) matched the sequence with no consecutive duplicate frames. [Headless playback](playback.log) exited normally with zero reported drops. AAC matched the review cut byte for byte. [Three comparisons](sync.log) found zero sample lag at 12 kHz. No listening test.

## Assumptions and deviations
Local 2D tracking guided keyed IK, authored depth and fingers. The pleats use damped motion and corrective shapes. Crossed steps are less pronounced, hands pass in front of the horns, and the skirt obscures the raised knee. The final kneel and hand placement differ from the drawing. The 3D motion remains an approximation.

## Open questions and suggested next step
The project is still unregistered. Owner or Claude to resolve registration and independently review fidelity. Worker QA only. Previous cuts remain in place. Personal use only.

