"""Loopback-only JSON review interface, using the native Blood engine."""
import argparse, html, http.server, json, pathlib, secrets, subprocess, tempfile
MAX=1048576
PAGE='''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>__NAME__ · Local review</title>
<style>body{font:17px system-ui,sans-serif;background:#f5f6f9;color:#20242e;margin:0}main{max-width:1000px;margin:32px auto;padding:22px}h1{margin:0;font-size:2rem;letter-spacing:-.03em}p{line-height:1.5;color:#4b5563}section{background:white;border:1px solid #d6d9df;border-radius:14px;padding:22px;margin:18px 0}label{display:block;font-weight:600;margin:12px 0}textarea,pre{width:100%;box-sizing:border-box;border:1px solid #b3bbc8;border-radius:8px;padding:12px;white-space:pre-wrap;overflow-wrap:anywhere;font:14px ui-monospace,monospace;min-height:170px;background:#fafbfc}button,select{font:inherit;padding:10px 16px;border-radius:8px;border:1px solid #a5adbc;background:white;color:#182338}button.primary{background:#952f40;color:white;border-color:#952f40}button:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #2563eb}#status{min-height:1.5em}footer{font-size:.85rem;color:#4b5563}.toolbar{display:flex;gap:12px;flex-wrap:wrap}</style>
<main><h1>__NAME__</h1><p>Local legal engineering review. Reports require verification against original source material.</p>
<section><label for="mode">Workflow</label><select id="mode"><option>analyze</option><option>advanced</option><option selected>pro</option></select>
<label for="payload">JSON input</label><textarea id="payload" spellcheck="false"></textarea>
<div class="toolbar"><button id="load">Load example</button><button id="run" class="primary">Run analysis</button></div></section>
<section><h2>Report</h2><div id="status" role="status"></div><pre id="result" tabindex="0"></pre><button id="save" disabled>Save report</button></section>
<footer>Runs locally on the compiled Blood engine. There is no external model call.</footer></main>
<script nonce="__TOKEN__">
const mode=document.querySelector('#mode'), input=document.querySelector('#payload'), result=document.querySelector('#result'), status=document.querySelector('#status'), run=document.querySelector('#run'), save=document.querySelector('#save');
let current=null;
async function load(){const r=await fetch('/example/'+mode.value,{headers:{'X-Review-Token':'__TOKEN__'}});if(!r.ok)throw Error('Example unavailable');input.value=await r.text()}
document.querySelector('#load').onclick=()=>load().catch(e=>status.textContent=e.message);
run.onclick=async()=>{run.disabled=true;save.disabled=true;current=null;result.textContent='';status.textContent='Running…';try{const payload=input.value;const r=await fetch('/run',{method:'POST',headers:{'Content-Type':'application/json','X-Review-Token':'__TOKEN__'},body:JSON.stringify({mode:mode.value,payload})});const raw=await r.text();if(!r.ok)throw Error('Request failed');current=raw;result.textContent=raw;status.textContent='Analysis finished. Review the report.';save.disabled=false}catch(e){status.textContent=e.message}finally{run.disabled=false}};
save.onclick=()=>{if(current===null)return;const u=URL.createObjectURL(new Blob([current],{type:'application/json'}));const a=document.createElement('a');a.href=u;a.download='blood-report.json';a.click();URL.revokeObjectURL(u)};
load().catch(e=>status.textContent=e.message);
</script></html>'''
def make_server(binary,examples,name,port):
    token=secrets.token_hex(32)
    modes={"analyze":"input.json","advanced":"advanced.json","pro":"pro.json"}
    class Handler(http.server.BaseHTTPRequestHandler):
        def setup(self):
            super().setup();self.connection.settimeout(35)
        def log_message(self,*args):pass
        def respond(self,status,raw,kind="application/json"):
            self.send_response(status);self.send_header("Content-Type",kind);self.send_header("Content-Length",str(len(raw)))
            self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy",f"default-src 'none'; script-src 'nonce-{token}'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers();self.wfile.write(raw)
        def error(self,status,message):self.respond(status,json.dumps({"error":message}).encode())
        def allowed(self):return self.headers.get("Host")==f"127.0.0.1:{self.server.server_port}"
        def authorized(self):
            return self.allowed() and secrets.compare_digest(self.headers.get("X-Review-Token",""),token) and self.headers.get("Origin",f"http://127.0.0.1:{self.server.server_port}")==f"http://127.0.0.1:{self.server.server_port}"
        def do_GET(self):
            if not self.allowed():return self.error(403,"Host refused")
            if self.path=="/":return self.respond(200,PAGE.replace("__NAME__",html.escape(name)).replace("__TOKEN__",token).encode(),"text/html; charset=utf-8")
            if self.path.startswith("/example/") and self.authorized():
                mode=self.path.removeprefix("/example/")
                if mode in modes:return self.respond(200,(examples/modes[mode]).read_bytes())
            self.error(404,"Unknown route")
        def do_POST(self):
            if self.path!="/run" or not self.authorized():return self.error(403,"Request refused")
            try:
                if self.headers.get("Transfer-Encoding") or self.headers.get_content_type()!="application/json":raise ValueError()
                length=int(self.headers.get("Content-Length","0"))
                if not 0<length<=MAX:raise ValueError()
                message=json.loads(self.rfile.read(length))
                if set(message)!={"mode","payload"} or message["mode"] not in modes:raise ValueError()
                if not isinstance(message["payload"],str):raise ValueError()
                raw=message["payload"].encode()
                json.loads(raw,parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
                if len(raw)>MAX:raise ValueError()
                with tempfile.TemporaryDirectory() as tmp:
                    path=pathlib.Path(tmp)/"request.json";path.write_bytes(raw)
                    output=subprocess.check_output([binary,message["mode"],str(path)],timeout=30,stderr=subprocess.DEVNULL)
                if len(output)>16*MAX:raise ValueError()
                json.loads(output)
                self.respond(200,output)
            except (ValueError,TypeError,KeyError,UnicodeError,subprocess.SubprocessError,OSError):
                self.error(400,"Input rejected or analysis failed")
    return http.server.HTTPServer(("127.0.0.1",port),Handler)

def main():
    p=argparse.ArgumentParser();p.add_argument("binary");p.add_argument("--port",type=int,default=8765);a=p.parse_args()
    repo=pathlib.Path(__file__).resolve().parents[1]
    server=make_server(str(pathlib.Path(a.binary).resolve()),repo/"examples",repo.name,a.port)
    print(f"http://127.0.0.1:{server.server_port}",flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
if __name__=="__main__":main()
