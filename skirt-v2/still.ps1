$font="fontfile='C\:/Windows/Fonts/segoeuib.ttf'"
$font2="fontfile='C\:/Windows/Fonts/segoeui.ttf'"
$ink='0xf8f5ff'
$bg='0x15172c'
$violet='0xc8b6fc'
$green='0x9ef5e2'
$entries=foreach ($sample in 'oblique-231','straight-457','oblique-473') { foreach ($cut in 'old','new') {"file 'preview/$cut$sample.png'"} }
$entries | Set-Content still-list.txt
$vf="crop=416:394:2:144,tile=2x3:padding=5:color=$bg,pad=1014:1292:175:100:color=$bg"
$vf+=",drawtext=${font}:text='LILAC DRAGON':x=18:y=20:fontsize=21:fontcolor=$violet"
$vf+=",drawtext=${font2}:text='Pleated skirt   /   Motion study':x=186:y=17:fontsize=24:fontcolor=$ink"
$vf+=",drawtext=${font}:text='Original':x=186:y=61:fontsize=24:fontcolor=$violet,drawtext=${font}:text='Revised':x=607:y=61:fontsize=24:fontcolor=$green"
$i=0
foreach ($label in 'Knee lift','Landing','Crouch') {
 $y=260+399*$i
 $num=@(231,457,473)[$i]
 $vf+=",drawtext=${font}:text='$label':x=18:y=${y}:fontsize=23:fontcolor=$ink,drawtext=${font2}:text='Frame $num':x=18:y=$($y+35):fontsize=18:fontcolor=$violet"
 $i++
}
ffmpeg -loglevel error -f concat -i still-list.txt -vf $vf -frames:v 1 -q:v 2 lilac-dragon-skirt-comparison.jpg
ffmpeg -loglevel error -i lilac-dragon-skirt-comparison.jpg -vf scale=560:-2 -frames:v 1 mini.jpg

