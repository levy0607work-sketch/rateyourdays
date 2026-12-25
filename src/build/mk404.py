# make the live site's 404 page (vercel serves public/404.html for any wrong address): python3 work/mk404.py out.html
import sys, re, json, os
here = os.path.dirname(os.path.abspath(__file__))
src = next(p for p in (here + '/../rateyourdays/index.html', here + '/../index.en.html', here + '/../index.html') if os.path.exists(p))
s = open(src, encoding='utf-8').read()
rows = re.findall(r'"([^"]{32})"', s[s.index('const MASCOT = ['):s.index('const MPAL')])
assert len(rows) == 32
def put(x, y, art):
    for dy, a in enumerate(art):
        r = list(rows[y + dy])
        for dx, c in enumerate(a):
            if c != ' ': r[x + dx] = c
        rows[y + dy] = ''.join(r)
for y in range(2, 10): put(6, y, ['w' * 20])
four = ['r  r', 'r  r', 'rrrr', '   r', '   r', '   r']
put(8, 3, four); put(14, 3, ['rrrr', 'r  r', 'r  r', 'r  r', 'r  r', 'rrrr']); put(20, 3, four)
put(9, 17, ['kykyk'[:3], 'yky', 'kyk']); put(20, 17, ['kyk', 'yky', 'kyk'])
put(14, 21, ['ykky', 'kyyk'])
pal = {'k': '#020B1A', 'w': '#FDFDFF', 'r': '#E8363F', 'y': '#FFD23F', 'o': '#F2A900', 'p': '#FF8FA3'}
blob = '<svg viewBox="0 0 32 32" shape-rendering="crispEdges" aria-hidden="true">'
for y, r in enumerate(rows):
    for m in re.finditer(r'([^.])\1*', r):
        blob += f'<path fill="{pal[m[1]]}" d="M{m.start()} {y}h{len(m[0])}v1h-{len(m[0])}z"/>'
blob += '</svg>'
pxvi = open(here + '/pxvi.css', encoding='utf-8').read()
html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>404 · rateyourdays</title>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Nunito:wght@500;700;800&display=swap" rel="stylesheet">
<style>
''' + pxvi + '''
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;padding:60px 16px 32px;font:500 17px/1.55 Nunito,system-ui,sans-serif;color:#020B1A;background:linear-gradient(#2E74D0,#86B4EE) fixed}
.card{position:relative;width:min(560px,100%);background:#FBFCFF;border:3px solid #020B1A;box-shadow:10px 10px 0 rgba(2,11,26,.55)}
.binder{position:absolute;top:-30px;left:0;right:0;display:flex;justify-content:space-around;padding:0 12%}
.binder i{width:14px;height:46px;background:#c8d4e3;border:3px solid #020B1A;box-shadow:inset -4px 0 0 #7f93ab}
.strip{height:30px;background:#E8363F;border-bottom:3px solid #020B1A;box-shadow:inset 0 6px 0 #ff8a8f,inset 0 -6px 0 #b81f28}
.in{padding:26px 18px 32px;text-align:center;background:linear-gradient(#dfe8f6 1px,transparent 1px) -1px -1px/24px 24px,linear-gradient(90deg,#dfe8f6 1px,transparent 1px) -1px -1px/24px 24px}
svg{display:block;width:170px;margin:0 auto 14px}
h1{margin:0 0 12px;font:400 20px/1.6 "Press Start 2P",monospace;color:#164A99}
:lang(vi) h1{font:800 22px/1.95 PxVi,monospace;letter-spacing:.12em;word-spacing:.35em}
p{margin:0 0 8px;overflow-wrap:anywhere}
s{color:#c8202a;font-weight:700}
.go{display:inline-block;margin-top:10px;padding:14px 20px;font-weight:800;color:inherit;text-decoration:none;background:#FFD23F;border:3px solid #020B1A;box-shadow:3px 3px 0 #020B1A}
.go:hover{background:#ffe070}.go:active{transform:translate(3px,3px);box-shadow:none}
.go:focus-visible{outline:3px dashed #164A99;outline-offset:3px}
</style>
</head>
<body>
<main class="card">
<div class="binder"><i></i><i></i><i></i><i></i></div><div class="strip"></div>
<div class="in">
''' + blob + '''
<h1 id="h">this page doesn't exist.</h1>
<p><span id="a">you went to:</span> <s id="u"></s></p>
<p id="b">here's the right link:</p>
<a class="go" id="go" href="/">rateyourdays.vercel.app</a>
</div></main>
<script>
var L = null; try { L = localStorage.getItem('ryd-lang'); } catch (e) {}
if (!L) L = /^vi/i.test(navigator.language || '') ? 'vi' : 'en';
if (L === 'vi') {
  document.documentElement.lang = 'vi';
  document.getElementById('h').textContent = 'trang này không tồn tại.';
  document.getElementById('a').textContent = 'bạn vừa vào:';
  document.getElementById('b').textContent = 'link đúng nè:';
}
var p = location.pathname; try { p = decodeURIComponent(p); } catch (e) {}
document.getElementById('u').textContent = location.host + (p.length > 60 ? p.slice(0, 60) + '…' : p);
document.getElementById('go').textContent = location.host;
</script>
</body>
</html>
'''
open(sys.argv[1], 'w', encoding='utf-8').write(html)
