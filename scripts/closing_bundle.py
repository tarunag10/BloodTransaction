"""Create an integrity-checked candidate closing archive. Never performs closing."""
import argparse, hashlib, io, json, pathlib, subprocess, tempfile, zipfile

def build(binary,payload,scenario_id,root,files,output):
    with tempfile.TemporaryDirectory() as t:
        p=pathlib.Path(t)/"input.json";p.write_text(json.dumps(payload))
        report=json.loads(subprocess.check_output([binary,"pro",str(p)],timeout=30))
    results=[r for r in report["scenarios"] if r["id"]==scenario_id]
    if len(results)!=1 or results[0]["status"]!="candidate_ready":raise ValueError("scenario not ready")
    scenarios=[r for r in payload["scenarios"] if r["id"]==scenario_id]
    if len(scenarios)!=1:raise ValueError("ambiguous scenario")
    source=scenarios[0]
    required={d["id"] for d in source["closing"]["deliverables"] if d["required"]}
    required.update(c["evidence"] for c in source["closing"]["conditions"] if c["required"])
    required.update(s["evidence"] for s in source["closing"]["signatures"] if s["required"])
    required.update(a["evidence"] for a in source["approvals"] if a["role"] in payload["required_roles"])
    if not required.issubset(files) or not 1<=len(files)<=256:raise ValueError("required deliverable/evidence files missing")
    records=[];blobs={};total=0
    for key,name in sorted(files.items()):
        path=pathlib.Path(root)/name
        if not key.strip() or pathlib.PurePath(name).name!=name or path.is_symlink() or not path.is_file():raise ValueError("invalid archive source")
        total+=path.stat().st_size
        if total>64*1024*1024:raise ValueError("archive too large")
        raw=path.read_bytes()
        entry=f"documents/{len(records)+1:04d}-{name}"
        records.append({"id":key,"entry":entry,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()})
        blobs[entry]=raw
    manifest={"status":"candidate_closing_bundle_not_execution","scenario_id":scenario_id,"files":records,"report":results[0]}
    data=io.BytesIO()
    with zipfile.ZipFile(data,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json",json.dumps(manifest,indent=2))
        for name,raw in blobs.items():z.writestr(name,raw)
    with zipfile.ZipFile(io.BytesIO(data.getvalue())) as z:
        for r in records:
            if hashlib.sha256(z.read(r["entry"])).hexdigest()!=r["sha256"]:raise ValueError("archive verification failed")
    with open(output,"xb") as f:f.write(data.getvalue())
    return manifest

def main():
    p=argparse.ArgumentParser()
    for name in ["binary","payload","scenario","root","files","output"]:p.add_argument(name)
    a=p.parse_args()
    print(json.dumps(build(a.binary,json.loads(pathlib.Path(a.payload).read_text()),a.scenario,a.root,json.loads(pathlib.Path(a.files).read_text()),a.output)))
if __name__=="__main__":main()
