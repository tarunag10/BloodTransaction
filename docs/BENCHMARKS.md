# Benchmark plan

No speed claim is made. Run on a fixed CPU and pinned compiler; compare output equality first, then record cold and warm wall time, CPU time and peak RSS for 1, 10, 100 and 256 records, Unicode and adversarial duplicate cases. Include compiler flags, OS, memory, input digest and baseline implementation in any published results.

## Measured example

Run `python3 scripts/benchmark.py /path/to/binary`. The checked-in `benchmark-sample.json` records 15 process invocations per command on the local Linux verification host. These are startup-inclusive synthetic fixture timings, not comparisons against another implementation or production throughput.

## Comparative CLI harness

Run `python3 scripts/compare_baseline.py /absolute/binary pro examples/pro.json '["python3","reference.py","{input}"]'`. The baseline must implement the same report schema; it refuses unequal reports. Results include process start, JSON and I/O, not just computation. Run multiple sizes and a warm-service benchmark before claiming speedups.
