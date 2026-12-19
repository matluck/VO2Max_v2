"""Generate standalone viewer after running layout.py."""
from pathlib import Path
src=Path('viewer.tpl').read_text(encoding='utf8')
assert src.count('@@MESH@@')==1
Path('OpenVO2-V06.html').write_text(src.replace('@@MESH@@',Path('mesh.b64').read_text()),encoding='utf8')
