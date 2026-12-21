# Split blend files

GitHub's web upload caps files at 25 MB, so the two motion-v8 blend files
(about 38 MB each) are stored here in two parts each. Reassemble before opening in Blender.

## lilac-dragon-shorts-v8-final.blend (37,922,129 bytes)
Parts: `lilac-dragon-shorts-v8-final.blend.part00`, `lilac-dragon-shorts-v8-final.blend.part01`
SHA-256 of reassembled file: `12fc581ac916590a2c5feca05354926c7067beba8974301ab276bd421ed80086`

## lilac-dragon-shorts-v8.blend (37,921,992 bytes)
Parts: `lilac-dragon-shorts-v8.blend.part00`, `lilac-dragon-shorts-v8.blend.part01`
SHA-256 of reassembled file: `718ed40ac7938482467e058eb3dfdbb3b6557dfaa00dd2b6b9662e425be92426`

## Reassemble

Windows (PowerShell):
```powershell
cmd /c copy /b lilac-dragon-shorts-v8-final.blend.part00+lilac-dragon-shorts-v8-final.blend.part01 lilac-dragon-shorts-v8-final.blend
cmd /c copy /b lilac-dragon-shorts-v8.blend.part00+lilac-dragon-shorts-v8.blend.part01 lilac-dragon-shorts-v8.blend
```

macOS / Linux:
```sh
cat lilac-dragon-shorts-v8-final.blend.part00 lilac-dragon-shorts-v8-final.blend.part01 > lilac-dragon-shorts-v8-final.blend
cat lilac-dragon-shorts-v8.blend.part00 lilac-dragon-shorts-v8.blend.part01 > lilac-dragon-shorts-v8.blend
```
