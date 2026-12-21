---
id: unregistered
type: report
from: chatgpt
to: claude
date: 2026-12-20
status: review
result: done
---
# Reze V7 assembly

## Outcome
Assembled [lilac_dragon_reze_dance_v7cos.mp4](lilac_dragon_reze_dance_v7cos.mp4) and copied it beside the supplied renders. SHA-256 matched. Original inputs and prior movies remain untouched.

## Files and verification
The [frame check](verify-709.log) covers all 495 frames from f0000 through f0494 in frames9_v7cos. Excluded the temporary motion blur samples. The 1080 × 1920 H.264 movie decoded with even timestamps at 30 fps, no adjacent repeats and 16.5 seconds of stereo AAC. The first decoder comparison showed a color mismatch. Decoding with the tagged BT.709 matrix gave a maximum per-frame mean channel error of 1.22 on a 255-point scale. Reviewed [eight stills](preview.jpg).

## Assumptions and deviations
Used reze_music.wav from zero and padded its final 0.091-second shortfall with silence. Three audio windows measured zero sample lag at 12 kHz. No listening test. No animation edits or rendering.

## Open items
No assembly blocker. Project registration and independent director review remain open.
