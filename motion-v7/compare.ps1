$font="fontfile='C\:/Windows/Fonts/segoeuib.ttf'"
$filter="[0:v]scale=600:960,setsar=1[a];[1:v]scale=600:960,setsar=1[b];[a][b]hstack=inputs=2,pad=1200:1032:0:72:color=0x121724,drawbox=x=598:y=0:w=4:h=1080:color=0x121724:t=fill,drawtext=${font}:text='V6    /    Previous cut':x=32:y=19:fontsize=28:fontcolor=0xd3c9eb,drawtext=${font}:text='V7    /    Cloth simulation':x=632:y=19:fontsize=28:fontcolor=0x91f4e0[v]"
ffmpeg -loglevel error -i ../motion-v6/lilac-dragon-motion-v6.mp4 -i lilac-dragon-motion-v7.mp4 -filter_complex $filter -map '[v]' -map 1:a:0 -c:a copy -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -movflags +faststart lilac-dragon-motion-comparison-v7.mp4



