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
async function fixture(t, request) {
  const [left,right] = InMemoryTransport.createLinkedPair();
  const c = client();
  const server = createServer(key, request);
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
