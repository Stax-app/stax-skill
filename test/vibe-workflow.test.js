// Offline: runs the skill's published example through the real adapter with a mocked
// Stax. It checks the payloads and the documents, not how a model follows the skill.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { InMemoryTransport } from '@modelcontextprotocol/sdk/inMemory.js';
import { createServer, endpoint } from '../adapter.js';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const skill = read('skills/stax-vibe-trading/SKILL.md');
const draft = read('skills/stax-vibe-trading/example.md');
const guide = read('docs/vibe-trading.md');
const example = JSON.parse(read('skills/stax-vibe-trading/example.json'));
const [screen, candidate, baseline, higherCosts] = example.steps;
const supported = ['screen_stocks', 'backtest'];

async function connect(t, responses = []) {
  const sent = [];
  const queue = [...responses];
  const [left, right] = InMemoryTransport.createLinkedPair();
  const client = new Client({name: 'vibe-workflow-test', version: '1'});
  const server = createServer('test-only-fake-key', async (url, {method, body}) => {
    sent.push({url, method, body: JSON.parse(body)});
    assert.ok(queue.length, 'unexpected request to Stax');
    return Response.json({jsonrpc: '2.0', id: 1,
      result: {content: [{type: 'text', text: JSON.stringify(queue.shift())}]}});
  });
  t.after(async () => {await client.close(); await server.close()});
  await Promise.all([server.connect(left), client.connect(right)]);
  return {client, sent};
}

test('discovers the two read-only tools, then sends the planned calls in order', async t => {
  const {client, sent} = await connect(t, example.steps.map(step => step.syntheticResponse));
  const {tools} = await client.listTools();
  assert.deepEqual(tools.map(tool => tool.name), supported);
  assert.ok(tools.every(tool => tool.annotations.readOnlyHint && !tool.annotations.destructiveHint));
  assert.equal(sent.length, 0);

  for (const [index, step] of example.steps.entries()) {
    const result = await client.callTool(step.call);
    assert.ok(!result.isError, step.id);
    assert.deepEqual(JSON.parse(result.content[0].text), step.syntheticResponse);
    assert.equal(sent.length, index + 1);
  }
  assert.deepEqual(sent, example.steps.map(({call}) => ({url: endpoint, method: 'POST',
    body: {jsonrpc: '2.0', id: 1, method: 'tools/call', params: call}})));
  assert.deepEqual(sent.map(({body}) => body.params.name),
    ['screen_stocks', 'backtest', 'backtest', 'backtest']);
});

test('the plan avoids look-ahead and changes one thing per comparison', () => {
  const rule = candidate.call.arguments;
  assert.equal(screen.call.arguments.asOfDate, rule.startDate);
  assert.deepEqual(screen.call.arguments.filters, rule.strategy.fundamentalFilters);
  assert.ok(rule.endDate < example.observedOn);
  assert.ok(screen.syntheticResponse.passedSymbols.length >= rule.strategy.positionSizing.maxPositions);
  for (const {call} of [candidate, baseline, higherCosts]) {
    assert.equal(call.arguments.includeVideoEvidence, true);
    assert.ok(call.arguments.strategy.tradingCosts.commission > 0);
    assert.ok(call.arguments.strategy.tradingCosts.slippage > 0);
  }

  // The baseline drops only the hypothesis filters.
  const sizeOnly = structuredClone(rule);
  sizeOnly.strategy.fundamentalFilters = rule.strategy.fundamentalFilters.filter(({metric}) => metric === 'market_cap');
  assert.ok(sizeOnly.strategy.fundamentalFilters.length < rule.strategy.fundamentalFilters.length);
  assert.deepEqual(baseline.call.arguments, sizeOnly);

  // The cost check doubles only commission and slippage.
  const doubled = structuredClone(rule);
  doubled.strategy.tradingCosts.commission *= 2;
  doubled.strategy.tradingCosts.slippage *= 2;
  assert.deepEqual(higherCosts.call.arguments, doubled);
});

test('rejects a mistyped step before it reaches Stax, then accepts the correction', async t => {
  const {client, sent} = await connect(t, [screen.syntheticResponse]);
  const {asOfDate, ...rest} = screen.call.arguments;
  const mistyped = await client.callTool({name: 'screen_stocks', arguments: {...rest, as_of_date: asOfDate}});
  assert.equal(mistyped.isError, true);
  assert.match(mistyped.content[0].text, /Did you mean asOfDate/);
  const {endDate, ...openEnded} = candidate.call.arguments;
  assert.equal((await client.callTool({name: 'backtest', arguments: openEnded})).isError, true);
  assert.equal(sent.length, 0);
  assert.ok(!(await client.callTool(screen.call)).isError);
  assert.equal(sent.length, 1);
});

test('mistakes inside strategy are forwarded unchecked, as the skill warns', async t => {
  const {client, sent} = await connect(t, [{synthetic: true}]);
  const {tradingCosts, ...strategy} = candidate.call.arguments.strategy;
  const args = {...candidate.call.arguments, strategy: {...strategy, trading_costs: tradingCosts}};
  assert.ok(!(await client.callTool({name: 'backtest', arguments: args})).isError);
  assert.deepEqual(sent[0].body.params.arguments, args);
  assert.match(skill, /misspelled fields inside it are not caught locally/);
});

test('proposed, trading and account tools are refused without contacting Stax', async t => {
  const {client, sent} = await connect(t);
  const proposed = [...guide.matchAll(/^### \d+\. `(\w+)`/gm)].map(match => match[1]);
  assert.equal(proposed.length, 3);
  assert.match(guide, /\*\*None of these exist\.\*\*/);
  for (const name of [...proposed, 'place_order', 'start_paper_trading', 'save_strategy', 'deploy']) {
    const result = await client.callTool({name, arguments: {}});
    assert.equal(result.isError, true, name);
    assert.match(result.content[0].text, /Unknown research tool/);
  }
  for (const name of proposed) assert.ok(!skill.includes(name), name);
  assert.equal(sent.length, 0);
});

test('the skill loads by name and the example draft reports every run', () => {
  const [, header] = skill.match(/^---\n([\s\S]*?)\n---\n/);
  assert.match(header, /^name: stax-vibe-trading$/m);
  const description = header.match(/^description: (.+)$/m)[1];
  assert.ok(description.length <= 1024);
  // An unquoted ": " would make the front matter invalid YAML.
  assert.ok(!description.includes(': '));
  for (const name of supported) assert.ok(skill.includes('`' + name + '`'));

  assert.match(example.notice, /SYNTHETIC/);
  assert.match(draft, /Synthetic example/);
  const row = (label, {totalReturn, maxDrawdown, trades}) => {
    const line = draft.split('\n').find(text => text.startsWith('| ' + label));
    assert.ok(line, label);
    assert.ok(line.includes(`| ${totalReturn.toFixed(1)}% | ${maxDrawdown.toFixed(1)}% |`), label);
    if (trades) assert.ok(line.endsWith(`| ${trades} |`), label);
  };
  row('Candidate |', candidate.syntheticResponse.metrics);
  row('Baseline', baseline.syntheticResponse.metrics);
  row('Candidate, higher costs', higherCosts.syntheticResponse.metrics);
  row('S&P 500', candidate.syntheticResponse.benchmark);
  assert.match(draft, /Not reviewed/);
  assert.match(draft, /no order was placed/);
});
