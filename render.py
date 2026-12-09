"""Deterministic frame renderer: drives index.html in headless Chrome, pipes PNG frames to ffmpeg.

usage: python render.py [start] [end] [out.mp4] [--stills 0,30,60]
"""
import base64, functools, http.server, os, subprocess, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
start = int(args[0]) if len(args) > 0 else 0
end = int(args[1]) if len(args) > 1 else 300
out = args[2] if len(args) > 2 else os.path.join(ROOT, 'out', 'preview.mp4')
stills = set()
ep = 'otto'
for a in sys.argv[1:]:
    if a.startswith('--stills='):
        stills = {int(v) for v in a.split('=', 1)[1].split(',') if v}
    if a.startswith('--ep='):
        ep = a.split('=', 1)[1]

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
Handler.log_message = lambda *a, **k: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_address[1]}/index.html?ep=' + ep

os.makedirs(os.path.join(ROOT, 'out', 'stills'), exist_ok=True)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-',
                       '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                      stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(url)
    try:
        pg.wait_for_function('window.ready === true && typeof window.renderFrame === "function"', timeout=60000)
    except Exception:
        print('NOT READY', errs); raise
    for f in range(start, end):
        data = pg.evaluate('(f) => { window.renderFrame(f); return document.getElementById("c").toDataURL("image/png"); }', f)
        png = base64.b64decode(data.split(',', 1)[1])
        ff.stdin.write(png)
        if f in stills:
            with open(os.path.join(ROOT, 'out', 'stills', f'{ep}_f{f:04d}.png'), 'wb') as fh:
                fh.write(png)
        if f % 30 == 0:
            print('frame', f, flush=True)
    if errs:
        print('console errors:', errs[:10])
    b.close()
ff.stdin.close(); ff.wait()
srv.shutdown()
print('wrote', out)
