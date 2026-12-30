// Thin local subprocess client. All domain computation runs in Blood.
import {mkdtempSync,writeFileSync,rmSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {execFileSync} from "node:child_process";
export function run(binary,payload,command="analyze",timeout=30000) {
  if(!["analyze","advanced"].includes(command)) throw new Error("unsupported command");
  const data=JSON.stringify(payload);
  if(Buffer.byteLength(data)>1048576) throw new Error("input exceeds 1 MiB");
  const dir=mkdtempSync(join(tmpdir(),"blood-sdk-"));
  try {
    const file=join(dir,"input.json");
    writeFileSync(file,data,{mode:0o600});
    return JSON.parse(execFileSync(binary,[command,file],{timeout,maxBuffer:32*1024*1024,encoding:"utf8"}));
  } finally {rmSync(dir,{recursive:true,force:true});}
}
