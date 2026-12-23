import { readFileSync } from 'node:fs';
import Ajv from 'ajv';
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';

export const endpoint = 'https://stax-mcp.staxvest.workers.dev/research';
export const tools = JSON.parse(readFileSync(new URL('./tools.json', import.meta.url)));
const ajv = new Ajv();
const validators = new Map(tools.map(tool => [tool.name, ajv.compile(tool.inputSchema)]));
const schemas = new Map(tools.map(tool => [tool.name, tool.inputSchema]));
const failure = text => ({isError: true, content: [{type: 'text', text}]});

function schemaError(errors) {
  const allowed = errors[0]?.params?.allowedValues;
  return 'Invalid arguments: ' + ajv.errorsText(errors, {dataVar: 'arguments'}) +
    (allowed ? ': ' + allowed.join(', ') : '');
}

function isCalendarDate(value) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(value + 'T00:00:00Z');
  return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === value;
}

// Rules tools.json only describes in prose. It must stay identical to the live
// catalog (test/live.js), so they are checked here instead of in the schema.
function inputError(name, args) {
  // The schema allows extra fields, so a misspelled optional one (as_of_date)
  // could otherwise be ignored and answer a different question.
  const plain = text => text.toLowerCase().replace(/[^a-z0-9]/g, '');
  const known = Object.keys(schemas.get(name).properties);
  for (const field of Object.keys(args)) {
    const match = known.find(item => item !== field && plain(item) === plain(field));
    if (match && !known.includes(field)) return `Unknown argument. Did you mean ${match}?`;
  }
  for (const field of ['asOfDate', 'startDate', 'endDate']) {
    if (known.includes(field) && args[field] !== undefined && !isCalendarDate(args[field])) {
      return `${field} must be a real calendar date in YYYY-MM-DD format, without a time.`;
    }
  }
  if (name === 'backtest') {
    if (args.startDate > args.endDate) return 'startDate must not be after endDate.';
    if (args.initialCapital <= 0) return 'initialCapital must be greater than 0.';
  } else {
    const index = args.filters.findIndex(item => item.operator === 'between' && item.value2 === undefined);
    if (index !== -1) return `filters[${index}] uses "between", which needs both value and value2.`;
  }
}

function keyError(key) {
  if (!key) return 'Set STAX_API_KEY in the server environment and restart the client.';
  // fetch rejects some of these characters with an error that looks like a network failure.
  if (!/^[\x21-\x7e]+$/.test(key)) return 'STAX_API_KEY is malformed: it contains a space, line break or ' +
    'unsupported character. Set only the key, without "Bearer", and restart the client.';
}

export function createServer(key, request = fetch) {
  const server = new Server({name: 'stax-labs', title: 'Stax Labs', version: '1.0.0'},
    {capabilities: {tools: {}}});
  server.setRequestHandler(ListToolsRequestSchema, async () => ({tools}));
  server.setRequestHandler(CallToolRequestSchema, async ({params}, {signal}) => {
    const {name, arguments: args} = params;
    if (!['screen_stocks', 'backtest'].includes(name)) return failure('Unknown research tool.');
    const valid = validators.get(name);
    if (!valid(args)) return failure(schemaError(valid.errors));
    const secret = key?.trim();
    const problem = inputError(name, args) ?? keyError(secret);
    if (problem) return failure(problem);
    const timeout = AbortSignal.timeout(55000);
    try {
      const response = await request(endpoint, {
        method: 'POST', redirect: 'error',
        signal: AbortSignal.any([signal, timeout]),
        headers: {'Content-Type': 'application/json', Accept: 'application/json, text/event-stream',
          Authorization: 'Bearer ' + secret},
        body: JSON.stringify({jsonrpc:'2.0', id:1, method:'tools/call', params:{name, arguments:args}})
      });
      if (response.status === 401) return failure('Stax did not accept STAX_API_KEY. Check the key and restart the client.');
      if (response.status === 403) return failure('Stax denied access. Check that your key and plan include API access.');
      if (response.status === 429) return failure('Stax rate limit reached. Wait before retrying.');
      if (!response.ok) return failure('Stax HTTP error ' + response.status);
      const {jsonrpc, id, result, error} = await response.json();
      if (Number.isInteger(error?.code)) return failure(`Stax rejected the request (JSON-RPC error ${error.code}).`);
      const content = result?.content;
      if (jsonrpc !== '2.0' || id !== 1 || error || !Array.isArray(content) || !content.length ||
          !content.every(item => item?.type === 'text' && typeof item.text === 'string' &&
            !item.text.includes(secret))) return failure('Unexpected Stax response.');
      return {content: content.map(({text}) => ({type:'text', text})), isError: result.isError === true};
    } catch (error) {
      // Never relay error.message: it can contain request headers, including the key.
      if (signal.aborted) return failure('Stax request cancelled.');
      if (timeout.aborted) return failure('Stax did not answer within 55 seconds. Try a shorter date range or fewer rules.');
      if (error instanceof SyntaxError) return failure('Unexpected Stax response.');
      return failure('Could not reach Stax. Check your connection and try again.');
    }
  });
  return server;
}
