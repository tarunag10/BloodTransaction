import sys,json,subprocess,pathlib
b=sys.argv[1]
p=pathlib.Path("examples")
messages=[{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"smoke","version":"1"}}},{"jsonrpc":"2.0","method":"notifications/initialized"},{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}},{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"analyze","arguments":{"payload":(p/"input.json").read_text()}}},{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"advanced","arguments":{"payload":(p/"advanced.json").read_text()}}},{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"advanced","arguments":{"payload":"invalid"}}}]
messages.append({"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"pro","arguments":{"payload":(p/"pro.json").read_text()}}})
r=subprocess.run([b,"mcp"],input="\n".join(map(json.dumps,messages))+"\n",text=True,capture_output=True,timeout=30,check=True)
responses={v.get("id"):v for v in map(json.loads,r.stdout.splitlines()) if "id" in v}
assert responses[1]["result"]["protocolVersion"]=="2025-11-25", responses
assert {v["name"] for v in responses[2]["result"]["tools"]}=={"analyze","advanced","pro"}, responses
for request,filename in [(3,"expected.json"),(4,"advanced-expected.json"),(7,"pro-expected.json")]:
 result=responses[request]["result"]
 assert not result.get("isError",False), result
 actual=json.loads(result["content"][0]["text"])
 assert actual==json.loads((p/filename).read_text()), (actual,filename)
assert responses[5]["result"]["isError"], responses[5]
print("MCP handshake, tool discovery, both real tools and failure path passed")
