"""Compare two equivalent external JSON CLI commands. Use {input} placeholder."""
import argparse,json,random,statistics,subprocess,time
def compare(binary,command,path,baseline,runs):
    commands={"blood":[binary,command,path],"baseline":[arg.replace("{input}",path) for arg in baseline]}
    if not baseline or not any("{input}" in x for x in baseline):raise ValueError("baseline needs {input} argument")
    outputs={k:json.loads(subprocess.check_output(v,timeout=30)) for k,v in commands.items()}
    if outputs["blood"]!=outputs["baseline"]:raise ValueError("report mismatch; not comparable")
    rng=random.Random(13);samples={k:[] for k in commands}
    for i in range(runs+2):
        keys=list(commands);rng.shuffle(keys)
        for k in keys:
            t=time.perf_counter_ns();subprocess.run(commands[k],check=True,timeout=30,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
            if i>=2:samples[k].append((time.perf_counter_ns()-t)/1e6)
    return {"workload":"startup-inclusive CLI wall time","runs":runs,"median_ms":{k:statistics.median(v) for k,v in samples.items()},"equal_reports":True}
def main():
    p=argparse.ArgumentParser();p.add_argument("binary");p.add_argument("command",choices=["analyze","advanced","pro"]);p.add_argument("input");p.add_argument("baseline_json",help='JSON argv array, including {input}');p.add_argument("--runs",type=int,default=15);a=p.parse_args()
    if not 3<=a.runs<=200:p.error("runs must be 3–200")
    print(json.dumps(compare(a.binary,a.command,a.input,json.loads(a.baseline_json),a.runs),indent=2))
if __name__=="__main__":main()
