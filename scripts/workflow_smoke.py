import pathlib,sys,tempfile,json,zipfile
from closing_bundle import build
b=str(pathlib.Path(sys.argv[1]).resolve())
payload=json.loads(pathlib.Path("examples/pro.json").read_text())
with tempfile.TemporaryDirectory() as t:
    p=pathlib.Path(t);files={}
    for name in ["approval","approval-note","signature-note","review-note","approve-note"]:
        f=p/(name+".txt");f.write_text("synthetic "+name);files[name]=f.name
    bundle=p/"closing.zip"
    r=build(b,payload,"ready",p,files,bundle)
    assert len(r["files"])==5
    with zipfile.ZipFile(bundle) as z:assert z.testzip() is None and len(z.namelist())==6
    for scenario,mapping in [("blocked",files),("ready",{"approval":"approval.txt"})]:
        try:build(b,payload,scenario,p,mapping,p/"bad.zip")
        except ValueError:pass
        else:raise AssertionError("unsafe bundle allowed")
    assert not (p/"bad.zip").exists()
print("Closing bundle integrity, incomplete approval and missing artifact rejection passed")
