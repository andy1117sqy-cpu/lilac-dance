---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-20
status: review
result: done
---
# Lilac Dragon V8 · Shorts

## Outcome
The shorts revision is ready for visual review. I keyed the fingers from the [original dance](https://youtube.com/shorts/o2rrJ7FDi-g), revised the raised leg and lowered the closing wrist 6.3 cm at frame 470. The existing character, camera, lighting, expressions, audio and earlier cuts are preserved.

## Files
- [Full movie](lilac-dragon-shorts-v8-precision.mp4) · [Editable Blender scene](lilac-dragon-shorts-v8-precision.blend) · [Synchronized V7 and V8](lilac-dragon-shorts-comparison-v8-precision.mp4)
- [Finger close-ups](lilac-dragon-finger-study-v8-precision.jpg) · [Lift and crouch](lilac-dragon-shorts-study-v8-precision.jpg) · [11-skill verification and limits](v8-verification.md)

## How it was verified
- Reopened the scene. Compared original, V7 and V8 at matched times, including the eye loop, pointing sweep, knee lift, jump and closing hand. Checked sampled front, oblique and rear views. Across 495 evaluated frames, no tested distinct-finger crossings remained. The final correction [rerendered 99 frames](reuse.log) and reused 396 verified unchanged renders from this revision.
- [Both exports decoded](precision-media.log) with 495 frames at 30 fps over 16.5 seconds and byte-identical V7 AAC. The standalone movie is 1080 × 1728. [All frames compared to renders](precision-integrity.log) with no repeated adjacent frames. The [1× headless run](precision-playback-status.log) and synchronized local source comparison reported zero drops. [Audio analysis](precision-sync.log) found zero lag in three windows. Visual review used samples and sequential frames. No listening test.

## Assumptions and deviations
This is reference-guided keyframing. The raised outer finger is interpreted as the little finger. Foreshortening and the thumb during the fast point still differ. The foot starts unfolding earlier than the drawing to reach the floor on the beat. The lower hand hangs 12.7 mm off the leg at frame 470. Inherited garment seam, detached mesh and UV warnings remain.

## Open questions and suggested next step
No export blocker. The work is unregistered and remains in its existing folder. Owner and Claude to resolve registration and review the motion. Worker checks are complete. Independent acceptance is pending.
