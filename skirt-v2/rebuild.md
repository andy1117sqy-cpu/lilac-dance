# Reproducing the skirt bake

Keep the review scene and the delivered v2 file untouched. Make a fresh sibling directory to skirt-v2 and copy just the following scripts there. Execute from that directory with Blender 5.2.3 and its bundled Python. Use the unchanged review scene for the input steps. All generated files are local to the working directory.

1. Run Blender in background mode on ../review/lilac-dragon-dance.blend with [extract.py](extract.py). This records the 26 × 240 surface grid, waist, legs, body and original movement in hip coordinates.
2. Run [solve.py](solve.py) with the bundled Python. It reads [pleat.py](pleat.py), [limit.py](limit.py) and [correct.py](correct.py). The damped response to hip motion and rotation uses eight integration substeps per frame. Adjust the spring frequency and damping in solve.py or the knee corrections in correct.py before rebuilding.
3. Run Blender on the review scene with [check.py](check.py) then [build.py](build.py) in that order. The output is lilac-dragon-skirt-v2.blend. The paired fitted-drape and 36 animated corrective channels store the complete result. Keep the skirt and outline channel curves synchronized. No scripts, external simulations or numerical caches are needed for normal playback.
4. Run [validate.py](validate.py) on the original, then on the reopened output, and [seam.py](seam.py) on the output. Repeat after each adjustment. [views.py](views.py) creates temporary diagnostic cameras for matched front and oblique previews in memory. It never saves the scene.
5. After geometry review, render frames 1–495 from the saved output camera. Encode the PNG sequence at 30 fps with libx264 CRF 14, yuv420p and faststart. Map video from the frames and stream-copy audio from the review MP4. Run [compare.ps1](compare.ps1) and [still.ps1](still.ps1) for comparisons, then [media-check.py](media-check.py) and [playback-v2.ps1](playback-v2.ps1) to check both streams and play the main cut headlessly.

The solver assumes this rig, skirt topology, existing review action and frame range. Changing the dance requires resampling and refitting these correctives.
