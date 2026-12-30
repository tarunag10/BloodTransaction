"""Reproducible wall-clock sample for compiled CLI. No speedup claim."""
import json,platform,statistics,subprocess,sys,time
binary=sys.argv[1];results={}
for command,file in [("analyze","examples/input.json"),("advanced","examples/advanced.json")]:
    times=[]
    for _ in range(15):
        t=time.perf_counter_ns()
        subprocess.run([binary,command,file],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=30)
        times.append((time.perf_counter_ns()-t)/1e6)
    results[command]={"runs":len(times),"median_ms":round(statistics.median(times),3),"min_ms":round(min(times),3),"max_ms":round(max(times),3)}
print(json.dumps({"platform":platform.platform(),"machine":platform.machine(),"workload":"checked-in synthetic example, process startup included","results":results},indent=2))
