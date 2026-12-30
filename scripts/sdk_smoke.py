import json,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from sdk.client import run
for cmd,stem in [("analyze","input"),("advanced","advanced")]:
    payload=json.loads(pathlib.Path("examples",stem+".json").read_text())
    expected=json.loads(pathlib.Path("examples","expected.json" if cmd=="analyze" else "advanced-expected.json").read_text())
    assert run(sys.argv[1],payload,cmd)==expected
print("Python SDK parity passed")

assert run(sys.argv[1],json.loads(pathlib.Path("examples/pro.json").read_text()),"pro")==json.loads(pathlib.Path("examples/pro-expected.json").read_text())
