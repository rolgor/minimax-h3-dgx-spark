from pathlib import Path

path = Path('/opt/ComfyUI/server.py')
text = path.read_text()
anchor = '        middlewares = [cache_control, deprecation_warning]\n'
assert text.count(anchor) == 1, 'ComfyUI middleware registration has changed'
path.write_text(text.replace(anchor, anchor +
    "        if os.environ.get('COMFY_ALLOWED_NETS'):\n"
    "            from lan_access import create_access_middleware\n"
    "            middlewares.insert(0, create_access_middleware())\n"))
