import assert from 'node:assert/strict';
import { tools, endpoint } from '../adapter.js';

const response = await fetch(endpoint, {
  method:'POST', redirect:'error', signal:AbortSignal.timeout(15000),
  headers:{'Content-Type':'application/json', Accept:'application/json, text/event-stream'},
  body:JSON.stringify({jsonrpc:'2.0', id:1, method:'tools/list'})
});
assert.equal(response.status, 200);
assert.deepEqual((await response.json()).result.tools, tools);
console.log('Live tool names, titles, descriptions, schemas and annotations match.');
