$env:SDL_VIDEODRIVER='dummy'
$env:SDL_AUDIODRIVER='dummy'
$path='internal-production/precision-reference-timing.mp4'
ffmpeg -v error -i ../o2rrJ7FDi-g.webm -i ../motion-v7/lilac-dragon-shorts-v7-tailored.mp4 -i lilac-dragon-shorts-v8-precision.mp4 -filter_complex "[0:v]fps=30,scale=324:576,setsar=1,pad=360:576:18:0[a];[1:v]scale=360:576,setsar=1[b];[2:v]scale=360:576,setsar=1[c];[a][b][c]hstack=inputs=3:shortest=1[o]" -map '[o]' -map 2:a:0 -c:v libx264 -preset fast -crf 16 -c:a copy -frames:v 495 $path
if ($LASTEXITCODE -eq 0) {
 ffplay -hide_banner -stats -autoexit -noframedrop -sync video $path *> internal-production/precision-reference-playback.log
 Get-Content internal-production/precision-reference-playback.log -Tail 2
}



