$env:SDL_VIDEODRIVER='dummy'
$env:SDL_AUDIODRIVER='dummy'
$watch=[Diagnostics.Stopwatch]::StartNew()
ffplay -hide_banner -loglevel info -stats -autoexit -noframedrop -sync video -vcodec h264 -analyzeduration 2000000 lilac-dragon-shorts-v7.mp4 *> shorts-playback.log
"exit $LASTEXITCODE elapsed $($watch.Elapsed.TotalSeconds)"
Get-Content shorts-playback.log -Tail 3





