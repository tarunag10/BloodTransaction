// Thin local subprocess client. All domain computation runs in Blood.
import {mkdtempSync,writeFileSync,rmSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {execFileSync} from "node:child_process";
// Reject numbers that JavaScript cannot transport losslessly in JSON.
function checkNumbers(value) {
  if(typeof value==="number"&&!Number.isSafeInteger(value)) throw new RangeError("non-integer or unsafe integer in JSON; use the Python SDK");
  if(typeof value==="bigint") throw new TypeError("BigInt cannot be encoded in standard JSON; use the Python SDK");
  if(value&&typeof value==="object") for(const child of Object.values(value)) checkNumbers(child);
}
export function run(binary,payload,command="analyze",timeout=30000) {
  if(!["analyze","advanced","pro"].includes(command)) throw new Error("unsupported command");
  checkNumbers(payload);
  const data=JSON.stringify(payload);
  if(Buffer.byteLength(data)>1048576) throw new Error("input exceeds 1 MiB");
  const dir=mkdtempSync(join(tmpdir(),"blood-sdk-"));
  try {
    const file=join(dir,"input.json");
    writeFileSync(file,data,{mode:0o600});
    const result=JSON.parse(execFileSync(binary,[command,file],{timeout,maxBuffer:32*1024*1024,encoding:"utf8"}));
    checkNumbers(result);
    return result;
  } finally {rmSync(dir,{recursive:true,force:true});}
}
