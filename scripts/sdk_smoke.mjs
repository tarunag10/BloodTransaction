import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {run} from "../sdk/client.mjs";
for(const [cmd,input,expected] of [["analyze","input.json","expected.json"],["advanced","advanced.json","advanced-expected.json"]]) {
  assert.deepEqual(run(process.argv[2],JSON.parse(readFileSync("examples/"+input,"utf8")),cmd),JSON.parse(readFileSync("examples/"+expected,"utf8")));
}
console.log("Node SDK parity passed");

assert.throws(()=>run(process.argv[2],{amount:Number.MAX_SAFE_INTEGER+1},"analyze"),RangeError);

assert.deepEqual(run(process.argv[2],JSON.parse(readFileSync("examples/pro.json","utf8")),"pro"),JSON.parse(readFileSync("examples/pro-expected.json","utf8")));
