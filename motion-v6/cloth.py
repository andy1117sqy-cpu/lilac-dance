from pathlib import Path
src=Path('solve.py').read_text()
src=src.replace("np.save('drape.npy',out)","np.save('shell.npy',out)")
exec(src)
