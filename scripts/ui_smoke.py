import json,pathlib,re,sys,threading,urllib.request,urllib.error
from local_ui import make_server
p=pathlib.Path("examples")
s=make_server(str(pathlib.Path(sys.argv[1]).resolve()),p,"Blood",0)
thread=threading.Thread(target=s.serve_forever,daemon=True);thread.start()
url=f"http://127.0.0.1:{s.server_port}"
try:
    page=urllib.request.urlopen(url).read().decode()
    token=re.search(r'nonce="([0-9a-f]{64})"',page).group(1)
    h={"X-Review-Token":token,"Content-Type":"application/json"}
    sample=json.load(urllib.request.urlopen(urllib.request.Request(url+"/example/pro",headers=h)))
    raw=json.dumps({"mode":"pro","payload":json.dumps(sample)}).encode()
    def request(headers,body=raw):
        return urllib.request.urlopen(urllib.request.Request(url+"/run",data=body,headers=headers),timeout=35)
    actual=json.load(request(h))
    assert actual==json.loads((p/"pro-expected.json").read_text())
    for bad_headers,bad_body,code in [({"Content-Type":"application/json"},raw,403),(dict(h,Origin="https://example.org"),raw,403),(h,b'{"mode":"shell","payload":{}}',400)]:
        try:
            request(bad_headers,bad_body)
            raise AssertionError("unsafe request accepted")
        except urllib.error.HTTPError as e:assert e.code==code
finally:s.shutdown();s.server_close();thread.join()
print("Loopback browser JSON workflow and rejection paths passed")
