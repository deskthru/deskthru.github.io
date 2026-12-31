"""Writes the pages from pages/ into the shared frame. Run: python3 build.py

In a page, {shot:name|what it shows} stands for a picture in assets/shots/, and {shot:name|what it shows|first} for one to load at once."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = 'https://deskthru.github.io'
REPO = 'https://github.com/deskthru/deskthru'
PAGES = {
    'index': ('Deskthru: your desk, thru your thumb', 'Your Mac on your iPhone: its screen, sound, keyboard and pointer, made for a small screen and one hand. No server, no account.', '/'),
    'privacy': ('Privacy | Deskthru', 'What Deskthru keeps on your devices, what leaves them, and how to delete it.', '/privacy'),
    'support': ('Help | Deskthru', 'How to set up Deskthru on your Mac and iPhone, and where to write.', '/support'),
    'vpn': ('Away from home | Deskthru', 'How to reach your Mac from anywhere with Deskthru, over Tailscale or another VPN you already use.', '/vpn'),
    '404': ('Page not found | Deskthru', 'This page does not exist.', '/404'),
}
FRAME = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="canonical" href="{site}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{about}">
<meta property="og:url" content="{site}{path}">
<meta property="og:image" content="{site}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/deskthru-icon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/deskthru-icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><div class="wrap">
<a href="/"><picture><source srcset="/assets/deskthru-logo-dark.svg" media="(prefers-color-scheme: dark)"><img src="/assets/deskthru-logo.svg" alt="Deskthru home" width="149" height="34"></picture></a>
<nav aria-label="Main"><a href="/#how">How it works</a><a href="/#price">Price</a><a href="/support">Help</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>Deskthru</span>
<nav aria-label="Footer"><a href="/privacy">Privacy</a><a href="{repo}/releases">Releases</a><a href="/support">Help</a><a href="mailto:desk@plainlab.dev">desk@plainlab.dev</a></nav>
<p>Deskthru is independent. It is not made, endorsed or sponsored by Apple or by any VPN it works over. Mac, iPhone and the other names belong to their owners.</p>
</div></footer>
</body>
</html>
'''
# Written by shots.py: each picture's widths and height.
SHOTS = json.loads((ROOT / 'assets/shots/shots.json').read_text())
SIZES = {'desktop': '(max-width: 760px) 86vw, 800px', 'phone-desk': '(max-width: 760px) 80vw, 640px', 'pair': '300px', 'question': '300px'}


def shot(found):
    name, alt, *first = found[1].split('|')
    about = SHOTS[name]
    upright = name in ('phone-start', 'phone-macs')
    sizes = SIZES.get(name, '(max-width: 760px) 60vw, 250px' if upright else '(max-width: 760px) 86vw, 480px')
    files = ', '.join(f'/assets/shots/{name}-{w}.webp {w}w' for w in about['widths'])
    big = max(about['widths'])
    load = 'fetchpriority="high"' if first else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="{files}" sizes="{sizes}">'
            f'<img src="/assets/shots/{name}-{big}.png" width="{big}" height="{about["height"]}" alt="{alt}" {load} decoding="async"></picture>')


for name, (title, about, path) in PAGES.items():
    body = (ROOT / 'pages' / f'{name}.html').read_text().strip()
    body = re.sub(r'\{shot:([^}]+)\}', shot, body).replace('{repo}', REPO)
    (ROOT / f'{name}.html').write_text(FRAME.format(title=title, about=about, path=path, site=SITE, repo=REPO, body=body))
