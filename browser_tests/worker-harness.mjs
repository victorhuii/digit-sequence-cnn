import {parentPort} from 'node:worker_threads';import {readFile} from 'node:fs/promises';
globalThis.postMessage=value=>parentPort.postMessage(value);
globalThis.fetch=async value=>{try{const data=await readFile(value);return {ok:true,json:async()=>JSON.parse(data),arrayBuffer:async()=>data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength)};}catch{return {ok:false};}};
await import('../browser/worker.mjs');parentPort.on('message',data=>globalThis.onmessage({data}));parentPort.postMessage({harnessReady:true});
