"""Register the pinned rgthree frontend files with ComfyUI's extension loader."""
from pathlib import Path

path = Path('/opt/ComfyUI/custom_nodes/rgthree-comfy/__init__.py')
source = path.read_text()
start = source.index('DIR_WEB_JS=')
end = source.index('nodes=[]', start)
old = source[start:end]
assert 'shutil.copytree(DIR_DEV_JS, DIR_WEB_JS, dirs_exist_ok=True)' in old
source = source[:start] + 'WEB_DIRECTORY = "./js"\n\n' + source[end:]
path.write_text(source.replace('import shutil\n', ''))
