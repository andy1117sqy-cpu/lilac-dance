from pathlib import Path
p=Path('../take.py').read_text()
header=p[:p.index('bodykeys=')].replace("exec(open('poses.py').read());",'').replace("open('stage.py'","open('../stage.py'").replace("encoding='utf8').read())","encoding='utf8').read().replace(\"'music.wav'\",\"'../music.wav'\"))")
Path('riglib.py').write_text(header)
tail=p[p.index('# Symmetric rotation'):].replace('speed-19','speed-22').replace('s.frame_set(1)','s.frame_set(1)').replace('review/lilac-dragon-dance.blend','action.blend').replace('//final-frames/','//frames/').replace('lilac-dragon-dance','new-action')
tail=tail[:tail.index('for name,t0')] + """for name,fr in [('Sweep',9),('Crown',18),('Shake',61),('Shade',89),('Answer',114),('Point',175),('Reach',190),('Lift',219),('Touch',244),('Salute',273),('Fan',300),('Cross',368),('V',443),('Land',450),('Finish',458)]:s.timeline_markers.new(name,frame=fr)
""" + tail[tail.index('for area in'):]
Path('bake.py').write_text(tail)

