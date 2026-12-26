#!/usr/bin/env python3
"""Puts the game together.

  python3 build.py                 index.html, style.css, game.js, sw.js at the repository root (what GitHub Pages serves)
  python3 build.py --page OUT      one page + img/ in OUT, for publishing as a Claude artifact

Pictures live in img/. When the studio has drawn new ones: python3 build.py --pictures STUDIO copies STUDIO/i/*.jpg to img/
and the positions of the numbers (STUDIO/r/*.json) to src/positions.json.
"""
import glob, hashlib, json, os, re, shutil, sys

D = os.path.dirname(os.path.abspath(__file__))
read = lambda p: open(os.path.join(D, p), encoding='utf8').read()
def write(p, t):
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True); open(p, 'w', encoding='utf8').write(t)

def pictures(studio):
    pos = {}
    for f in sorted(glob.glob(f'{studio}/i/*.jpg')): shutil.copy(f, f'{D}/img/')
    for f in sorted(glob.glob(f'{studio}/r/*.json')):
        p = json.load(open(f))
        if p and os.path.exists(f'{D}/img/{os.path.basename(f)[:-5]}.jpg'): pos[os.path.basename(f)[:-5]] = p
    old = json.loads(read('src/positions.json')) if os.path.exists(f'{D}/src/positions.json') else {}
    write(f'{D}/src/positions.json', json.dumps({**old, **pos}, sort_keys=True).replace('}, "', '},\n "') + '\n')

def story_files():
    """the stories; with DRAFT=1, a story in src/drafts takes the place of the one with the same first number"""
    at = {os.path.basename(f)[0]: f for f in glob.glob(f'{D}/src/stories/*.js')}
    if os.environ.get('DRAFT'): at |= {os.path.basename(f)[0]: f for f in glob.glob(f'{D}/src/drafts/*.js')}
    return [at[k] for k in sorted(at)]

def script():
    stories = '\n'.join(open(f, encoding='utf8').read() for f in story_files())
    pos = json.dumps(json.loads(read('src/positions.json')), separators=(',', ':'))
    hi = json.dumps([os.path.basename(f)[:-6] for f in sorted(glob.glob(f'{D}/img/*_x.jpg'))])
    return f"{{\nconst POS={pos},HI={hi};\n{read('src/helpers.js')}\n{stories}\n{read('src/patrol.js')}\n{read('src/app.js').replace('//MOVES',read('src/moves.js')+read('src/lamps.js'))}}}\n"

def used(js, css):
    """every picture the stories and the style ask for"""
    n = set(re.findall(r'img/([\w-]+)\.jpg', js + css)) | set(re.findall(r"imgL:\['\w+','(\w+)'", js)) | set(re.findall(r"\b(?:img2?|endpic|pic|cover|back|table):'(\w+)'", js)) | {'paper'}
    n |= set(re.findall(r"cast:\['(\w+)'", js))
    n |= {os.path.basename(f)[:-4] for f in glob.glob(f'{D}/img/*_x.jpg')}  # double-size versions, for looking closely
    for b in re.findall(r'bag:\{img:(.*?),items', js): n |= set(re.findall(r"'([a-z]\w*bag\d*)'", b))
    return n

DESC = "Unlock-style detective stories for the family, in English and French, played around one screen."
def main():
    js, css = script(), read('src/style.css')
    if '--page' in sys.argv:
        out = sys.argv[sys.argv.index('--page') + 1]; os.makedirs(f'{out}/img', exist_ok=True)
        for n in used(js, css): shutil.copy(f'{D}/img/{n}.jpg', f'{out}/img/')
        for f in glob.glob(f'{D}/img/*.png'): shutil.copy(f, f'{out}/img/')
        write(f'{out}/index.html', f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Three quiet mysteries</title>
<meta name="claude:search" content="A family escape game of detective stories, in English and French: a gentleman thief in a snowed-in manor, a sapphire on a night train, a sealed office in foggy London. Players share one screen, search an illustrated deck of numbered cards, flip them, work out hidden numbers, look through coloured glasses, work small machines and ask for hints. Inked, hand-coloured scenes. Also: escape room card game, puzzle game, jeu d'évasion.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@110..125,900&family=Bitter:ital,wght@0,500;0,700;0,800;1,500;1,700&family=Caveat:wght@700&family=Playfair+Display:wght@400..900&family=Special+Elite&display=swap">
<style>
{css}</style>
</head>
<body>
<div id="app"></div>
<div id="ov" hidden></div>
<div id="coach" role="status" hidden></div>
<script>
{js}</script>
</body>
</html>
'''); return print('page', out)
    write(f'{D}/style.css', read('src/fonts.css') + '\n' + css); write(f'{D}/game.js', js)
    write(f'{D}/index.html', f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Three quiet mysteries</title>
<meta name="description" content="{DESC}">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#143440">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="app"></div>
<div id="ov" hidden></div>
<div id="coach" role="status" hidden></div>
<script src="game.js"></script>
<script>if('serviceWorker'in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{{}});</script>
</body>
</html>
''')
    write(f'{D}/manifest.webmanifest', json.dumps({"name": "Three quiet mysteries", "short_name": "Mysteries", "description": DESC, "id": "./", "lang": "en", "categories": ["games", "entertainment"], "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#143440", "theme_color": "#143440",
        "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=1) + '\n')
    need = used(js, css); have = {os.path.basename(f)[:-4] for f in glob.glob(f'{D}/img/*.jpg')}
    files = [f'img/{n}.jpg' for n in sorted(need & have)] + sorted(os.path.relpath(f, D) for g in ('fonts/*.woff2', 'icons/*.png', 'img/*.png') for f in glob.glob(f'{D}/{g}')) + ['index.html', 'style.css', 'game.js', 'manifest.webmanifest']
    h = hashlib.sha1()
    for f in files: h.update(f.encode() + open(f'{D}/{f}', 'rb').read())
    write(f'{D}/sw.js', f'''// keeps the whole game on the device, so it plays without a connection
const V='mysteries-{h.hexdigest()[:10]}',FILES={json.dumps(['./'] + files)};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('mysteries-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method==='GET'&&new URL(e.request.url).origin===location.origin)e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request)))}});
''')
    print(len(files), 'files;', 'missing pictures:', sorted(need - have) or 'none', '; unused pictures:', sorted(have - need) or 'none')

if '--pictures' in sys.argv: pictures(sys.argv[sys.argv.index('--pictures') + 1])
main()
