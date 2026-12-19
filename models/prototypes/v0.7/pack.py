from pathlib import Path
import base64
src=Path('viewer.tpl').read_text(encoding='utf8')
assert src.count('@@MESH@@')==1
Path('OpenVO2-Compact.html').write_text(src.replace('@@MESH@@',base64.b64encode(Path('models.gz').read_bytes()).decode()),encoding='utf8')
