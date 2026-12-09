import base64, functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.abspath(__file__))
frames=[int(v) for v in sys.argv[1].split(',')]
ep=sys.argv[2] if len(sys.argv)>2 else 'otto'
H=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT); H.log_message=lambda *a,**k:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
os.makedirs(os.path.join(ROOT,'out','stills'),exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); errs=[]
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html?ep='+ep)
    try: pg.wait_for_function('window.ready===true && typeof window.renderFrame==="function"',timeout=60000)
    except Exception: print('NOT READY',errs); raise
    print(pg.evaluate('(()=>{const g=document.createElement("canvas").getContext("webgl2");const d=g.getExtension("WEBGL_debug_renderer_info");return d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):"?"})()'))
    for f in frames:
        d=pg.evaluate('(f)=>{window.renderFrame(f);return document.getElementById("c").toDataURL("image/png")}',f)
        open(os.path.join(ROOT,'out','stills',f'{ep}_t{f:04d}.png'),'wb').write(base64.b64decode(d.split(',',1)[1]))
    print('errors:',errs[:10]); b.close()
