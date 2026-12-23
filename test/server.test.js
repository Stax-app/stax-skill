import test from 'node:test';
import assert from 'node:assert/strict';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { InMemoryTransport } from '@modelcontextprotocol/sdk/inMemory.js';
import { createServer, endpoint, tools } from '../adapter.js';

const client = () => new Client({name:'stax-test', version:'1'});
const screen = {name:'screen_stocks', arguments:{filters:[{metric:'market_cap',operator:'gt',value:1e10}],asOfDate:'2025-06-30'}};
const backtest = {name:'backtest', arguments:{strategy:{name:'Fixture'},startDate:'2024-01-02',endDate:'2024-06-28'}};
const key = 'test-only-fake-key';
const reply = text => Response.json({jsonrpc:'2.0',id:1,result:{content:[{type:'text',text}]}});

test('stdio initializes and lists only research tools offline without a key', async t => {
  const c = client();
  t.after(() => c.close());
  await c.connect(new StdioClientTransport({command:process.execPath,args:['server.js'],env:{STAX_API_KEY:''}}));
  assert.deepEqual((await c.listTools()).tools.map(x=>x.name), ['screen_stocks','backtest']);
  assert.ok(tools.every(x => x.annotations.readOnlyHint && !x.annotations.destructiveHint));
  assert.match((await c.callTool(screen)).content[0].text, /STAX_API_KEY/);
});
async function fixture(t, request, secret = key) {
  const [left,right] = InMemoryTransport.createLinkedPair();
  const c = client();
  const server = createServer(secret, request);
  t.after(async () => {await c.close(); await server.close()});
  await Promise.all([server.connect(left),c.connect(right)]);
  return c;
}
for (const input of [screen,backtest]) test('forwards only the specified ' + input.name, async t => {
  let sent;
  const c = await fixture(t, (url, opts) => {sent = {url,opts}; return reply('fixture')});
  const out = await c.callTool(input);
  assert.equal(out.content[0].text,'fixture');
  assert.equal(sent.url,endpoint);
  assert.equal(sent.opts.redirect,'error');
  assert.equal(sent.opts.headers.Authorization,'Bearer '+key);
  assert.deepEqual(JSON.parse(sent.opts.body),{jsonrpc:'2.0',method:'tools/call',id:1,params:input});
});
test('rejects malformed arguments and other tools locally', async t => {
  let calls = 0;
  const c = await fixture(t, () => {calls++});
  for (const name of ['screen_stocks','backtest','deploy']) {
    assert.equal((await c.callTool({name,arguments:{}})).isError,true);
  }
  assert.equal(calls,0);
});
const withArgs = (input, extra) => ({name:input.name, arguments:{...input.arguments, ...extra}});
const filter = extra => withArgs(screen, {filters:[{metric:'market_cap',operator:'gt',value:1,...extra}]});
for (const [label, input, message] of [
  ['impossible date', withArgs(screen,{asOfDate:'2025-02-30'}), /asOfDate must be a real calendar date/],
  ['non-leap day', withArgs(screen,{asOfDate:'2025-02-29'}), /asOfDate must be/],
  ['date with a time', withArgs(backtest,{startDate:'2024-01-02T00:00:00Z'}), /startDate must be/],
  ['relative date', withArgs(backtest,{endDate:'today'}), /endDate must be/],
  ['reversed dates', withArgs(backtest,{startDate:'2024-07-01'}), /startDate must not be after endDate/],
  ['zero capital', withArgs(backtest,{initialCapital:0}), /initialCapital must be greater than 0/],
  ['between without value2', filter({operator:'between'}), /filters\[0\].*value2/],
  ['misspelled optional field', withArgs(screen,{as_of_date:'2024-01-02'}), /Did you mean asOfDate/],
  ['unknown operator', filter({operator:'above'}), /arguments\/filters\/0\/operator.*gt, gte/]
]) test('explains '+label+' without calling Stax', async t => {
  let calls = 0;
  const c = await fixture(t, () => {calls++; return reply('fixture')});
  const result = await c.callTool(input);
  assert.equal(result.isError,true);
  assert.match(result.content[0].text,message);
  assert.equal(calls,0);
});
test('still forwards valid edge cases and unrecognized extra fields', async t => {
  const sent = [];
  const c = await fixture(t, (url, opts) => {sent.push(JSON.parse(opts.body).params); return reply('fixture')});
  const inputs = [withArgs(screen,{asOfDate:'2024-02-29'}), withArgs(screen,{asOfDate:undefined,future:1}),
    filter({operator:'between',value2:5}), withArgs(backtest,{endDate:'2024-01-02',initialCapital:1})];
  for (const input of inputs) assert.ok(!(await c.callTool(input)).isError);
  assert.deepEqual(sent,JSON.parse(JSON.stringify(inputs)));
});
for (const secret of ['Bearer '+key, key+'\n'+key, key+'\u2019']) test('rejects malformed key '+JSON.stringify(secret), async t => {
  let calls = 0;
  const c = await fixture(t, () => {calls++; return reply('fixture')}, secret);
  const result = await c.callTool(screen);
  assert.equal(result.isError,true);
  assert.match(result.content[0].text,/STAX_API_KEY is malformed/);
  assert.ok(!JSON.stringify(result).includes(key));
  assert.equal(calls,0);
});
test('trims whitespace around the key', async t => {
  let sent;
  const c = await fixture(t, (url, opts) => {sent = opts; return reply('fixture')}, ' '+key+'\n');
  assert.ok(!(await c.callTool(screen)).isError);
  assert.equal(sent.headers.Authorization,'Bearer '+key);
});
for (const [label, respond, message] of [
  ['network failure', () => {throw new TypeError(key)}, /Could not reach Stax/],
  ['non-JSON body', () => new Response('<html>'+key), /Unexpected Stax response/],
  ['JSON-RPC error', () => Response.json({jsonrpc:'2.0',id:1,error:{code:-32602,message:key}}), /JSON-RPC error -32602/],
  ['rejected key', () => new Response(key,{status:401}), /did not accept STAX_API_KEY/],
  ['denied access', () => new Response(key,{status:403}), /denied access/]
]) test('distinguishes '+label, async t => {
  const c = await fixture(t, respond);
  const result = await c.callTool(screen);
  assert.equal(result.isError,true);
  assert.match(result.content[0].text,message);
  assert.ok(!JSON.stringify(result).includes(key));
});
test('reports a timeout as a timeout', async t => {
  const c = await fixture(t, (url, {signal}) => {throw signal.reason});
  t.mock.method(AbortSignal,'timeout', () => AbortSignal.abort(new DOMException('fixture','TimeoutError')));
  const result = await c.callTool(backtest);
  assert.equal(result.isError,true);
  assert.match(result.content[0].text,/within 55 seconds/);
});
test('client cancellation aborts the Stax request', async t => {
  const caller = new AbortController();
  let aborted;
  const upstream = new Promise(resolve => {aborted = resolve});
  const c = await fixture(t, (url, {signal}) => new Promise((_, reject) => {
    signal.addEventListener('abort', () => {aborted(); reject(signal.reason)});
    caller.abort();
  }));
  await assert.rejects(c.callTool(backtest,undefined,{signal:caller.signal}));
  await upstream;
});
for (const status of [401,403,429,500,'echo','network','invalid']) test('handles '+status+' safely', async t => {
  const c = await fixture(t, () => {
    if (status==='network') throw Error(key);
    if (status==='invalid') return Response.json({});
    if (status==='echo') return reply(key);
    return new Response(key,{status});
  });
  const result = await c.callTool(screen);
  assert.equal(result.isError,true);
  assert.ok(!JSON.stringify(result).includes(key));
});
