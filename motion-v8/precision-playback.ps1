$env:SDL_VIDEODRIVER='dummy'
$env:SDL_AUDIODRIVER='dummy'
$watch=[Diagnostics.Stopwatch]::StartNew()
ffplay -hide_banner -loglevel info -stats -autoexit -noframedrop -sync video -vcodec h264 -analyzeduration 2000000 lilac-dragon-shorts-v8-precision.mp4 *> precision-playback.log
"exit $LASTEXITCODE elapsed $($watch.Elapsed.TotalSeconds)"
Get-Content precision-playback.log -Tail 3











