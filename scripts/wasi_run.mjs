import {WASI} from "node:wasi";
import {readFileSync} from "node:fs";
const wasi=new WASI({version:"preview1",args:[],env:{},preopens:{},returnOnExit:true});
const mod=await WebAssembly.compile(readFileSync(process.argv[2]));
const instance=await WebAssembly.instantiate(mod,wasi.getImportObject());
const exit=wasi.start(instance);if(exit)process.exitCode=exit;
