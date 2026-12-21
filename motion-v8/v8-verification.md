# Lilac Dragon V8 · Shorts · Worker checks

The [editable scene](lilac-dragon-shorts-v8-precision.blend) builds on [V7 shorts](../motion-v7/lilac-dragon-shorts-v7-tailored.blend). Animation follows the original o2rrJ7FDi-g drawing changes with keyed rotations and interpolated movement. The source has a single viewpoint. It cannot establish hidden finger positions or depth. The earlier tutorials did not determine the new hand shapes.

## What changed

| Moment | Evidence and remaining differences |
|---|---|
| Hands | Opened both hands at the start. Keyed the thumb and index sweep at 168–216, the near-mouth point and side-on free hand at 219–240, the open fan through 319, the raised outer finger and the closing drape. The back of the hand and folded knuckles suggest a raised little finger at 393–426. This is an interpretation. |
| Lift | [Projected joint estimates](precision-metrics.log) at 324 × 576 show mean knee error decreasing from 16.03 to 11.40 px over frames 216–244. Ankle error grew from 10.17 to 10.62 px. The projected shin sits 7.2° from horizontal at 224 versus 17.4° in V7. The source holds through 243. V8 starts the return sooner to get within 5.5 mm of the floor at 244. |
| Wrist | The 95th percentile wrist rotation step fell from 30.70° to 27.47°. The largest step grew from 42.1° to 45.3° during the pointing reversal at 208. A sharp change remains. [Estimated wrist-relative fingertips](precision-hand.log) on the right improved at 213–240 and 455–495 but diverged at 171–211. Overall right-hand error rose slightly from 14.72 to 14.74 px. These sparse estimates are sensitive to foreshortening and digit identification. |
| Crouch | Mean projected wrist error during 450–495 fell from 19.52 to 15.12 px. [At 470](precision-delta.log) the right wrist is 6.3 cm lower and the middle fingertip 7.9 cm lower. The closing hand hangs near the knee with a measured 12.7 mm gap to the leg. The kneeling knee is about 0.64 mm above the stage. |
| Feet | [Sole samples](precision-holds.log) show 0.00 mm horizontal range at recorded precision over 17 fixed holds. Both feet clear 10 mm only at 439–449. Landing occurs at 450. Small sole offsets up to 5.14 mm remain during selected holds. |

Joint errors compare shoulder-relative wrists and hip-relative knees against confidence-filtered source tracks. The projection uses a common approximate 4.3 mm per reference pixel. The visual comparisons take priority where drawings overlap or switch suddenly.

## Installed skills

| Skill | Disposition and evidence |
|---|---|
| blender-core | Reopened in offline Blender 5.2.3 LTS. [Dependency check](precision-rig.log) found packed knit texture and music, no linked libraries and inherited weak references to base_maid.blend. |
| blender-character-rigging | Applied to wrist, forearm and finger curves. [Rig check](precision-rig_check.json) passed with existing mirror-roll warnings. Maximum four body influences. Outline weights match. No detected crossings between different digits including their bases in 495 frames after correction. [Test](palm.py) excludes shared vertices, same-digit folds and wrist-to-base joins. |
| blender-clothing | Checked fitted shorts and blouse. [Generic garment check](precision-garment.json) flagged the yoke at all 15 tested poses. [Surface checks](precision-fit.log) identified overlap with twill and waistband, none with non-twill body faces at the yoke. Existing blouse armhole intersections remain. No skirt or cloth solver is used in this version. |
| blender-asset-qa | [Generic QA](precision-qa_check.json) still fails the detached body shell check. The [static comparison](precision-static.log) found identical V7 and V8 geometry, grouping and weights across 184 mesh objects. Retained the modular character. |
| blender-retopology-uv | Checked UV data. Five zero-area body UV faces, high overlap and a missing UV map on the yoke remain. No rebake or topology change. |
| blender-hair-grooming | Checked evaluated hair against arms, eye materials, blouse and yoke throughout. No hits reported in those tests. Hair movement channels match V7. |
| blender-facial-shapekeys | [18 face keys](precision-face.json) with no empty shapes reported. Expression traces match V7. |
| blender-stylized-npr | Verified EEVEE and Standard display transform. [Shader comparison](precision-static.log) found no changes to the tested node types, numerical inputs or connections across 138 materials. |
| blender-lighting-lookdev | Verified camera and light samples against V7 throughout. Body, hair, horns and face retain at least 32.6 px horizontal and 83.0 px vertical frame margin. |
| blender-sculpting | Not applicable. The requested changes are pose and motion changes on a skinned model. No sculpt or remesh. |
| anime-character-studio | Compared hand silhouettes and staged poses with the original and V7. [Diagnostic views](precision-angles.jpg) use a temporary camera that can see beyond the backdrop. |

These are worker tests. The installed asset and garment checks have the exceptions above. Independent director review remains open.

