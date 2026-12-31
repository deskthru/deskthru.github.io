"""Puts pictures of the apps into assets/shots/. Run: python3 shots.py <folder>, then python3 build.py

The folder holds what tools/site-shots.py wrote in Deskthru's own repository, with the Mac app's windows from its SnapshotTests beside them.
The drawn desktop comes from shots/desktop.png. Needs ffmpeg and cwebp."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / 'assets/shots'
FROM = Path(sys.argv[1])
SIDEWAYS, UPRIGHT, DESK = (640, 1100, 1600), (360, 640), (720, 1200, 1800)
SHOTS = {'desktop': DESK, 'phone-desk': SIDEWAYS, 'phone-zoom': SIDEWAYS, 'phone-keys': SIDEWAYS, 'phone-controls': SIDEWAYS, 'phone-share': SIDEWAYS,
         'phone-start': UPRIGHT, 'phone-macs': UPRIGHT, 'pair': None, 'question': None}
OUT.mkdir(exist_ok=True)
for old in OUT.iterdir():
    old.unlink()


def size(file):
    return [int(n) for n in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', file], capture_output=True, text=True, check=True).stdout.strip().split(',')]


about = {}
for name, widths in SHOTS.items():
    source = ROOT / 'shots/desktop.png' if name == 'desktop' else FROM / f'{name}.png'
    # The Mac app's windows are small, so they keep their size.
    widths = widths or (size(source)[0],)
    for width in widths:
        png = OUT / f'{name}-{width}.png'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', source, '-map_metadata', '-1', '-vf', f'scale={width}:-2:flags=lanczos', png], check=True)
        subprocess.run(['cwebp', '-quiet', '-metadata', 'none', '-q', '86', png, '-o', png.with_suffix('.webp')], check=True)
        if width != max(widths):
            png.unlink()
    about[name] = {'widths': widths, 'height': size(OUT / f'{name}-{max(widths)}.png')[1]}
(OUT / 'shots.json').write_text(json.dumps(about, indent='\t') + '\n')
