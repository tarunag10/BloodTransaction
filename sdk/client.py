"""Thin local subprocess client; all analysis happens in the Blood binary."""
import json
import pathlib
import subprocess
import tempfile

def run(binary, payload, command="analyze", timeout=30):
    if command not in {"analyze", "advanced"}:
        raise ValueError("command must be analyze or advanced")
    encoded=json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if len(encoded)>1048576:
        raise ValueError("input exceeds 1 MiB")
    with tempfile.TemporaryDirectory() as directory:
        file=pathlib.Path(directory)/"input.json"
        file.write_bytes(encoded)
        result=subprocess.run([str(binary), command, str(file)], check=True, capture_output=True, timeout=timeout)
        return json.loads(result.stdout)
