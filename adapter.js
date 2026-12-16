import { readFileSync } from 'node:fs';
import Ajv from 'ajv';
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';

export const endpoint = 'https://stax-mcp.staxvest.workers.dev/research';
export const tools = JSON.parse(readFileSync(new URL('./tools.json', import.meta.url)));
const ajv = new Ajv();
const validators = new Map(tools.map(tool => [tool.name, ajv.compile(tool.inputSchema)]));
const failure = text => ({isError: true, content: [{type: 'text', text}]});

export function createServer(key, request = fetch) {
  const server = new Server({name: 'stax-labs', title: 'Stax Labs', version: '1.0.0'},
    {capabilities: {tools: {}}});
  server.setRequestHandler(ListToolsRequestSchema, async () => ({tools}));
  server.setRequestHandler(CallToolRequestSchema, async ({params}, {signal}) => {
    const {name, arguments: args} = params;
    if (!['screen_stocks', 'backtest'].includes(name)) return failure('Unknown research tool.');
    const valid = validators.get(name);
    if (!valid(args)) return failure(ajv.errorsText(valid.errors));
    if (!key?.trim()) return failure('Set STAX_API_KEY in the server environment and restart the client.');
    try {
      const response = await request(endpoint, {
        method: 'POST', redirect: 'error',
        signal: AbortSignal.any([signal, AbortSignal.timeout(55000)]),
        headers: {'Content-Type': 'application/json', Accept: 'application/json, text/event-stream',
          Authorization: 'Bearer ' + key.trim()},
        body: JSON.stringify({jsonrpc:'2.0', id:1, method:'tools/call', params:{name, arguments:args}})
      });
      if ([401,403].includes(response.status)) return failure('Check your Stax key and API access.');
      if (response.status === 429) return failure('Stax rate limit reached. Wait before retrying.');
      if (!response.ok) return failure('Stax HTTP error ' + response.status);
      const {jsonrpc, id, result, error} = await response.json();
      const content = result?.content;
      if (jsonrpc !== '2.0' || id !== 1 || error || !Array.isArray(content) || !content.length ||
          !content.every(item => item?.type === 'text' && typeof item.text === 'string' &&
            !item.text.includes(key.trim()))) return failure('Unexpected Stax response.');
      return {content: content.map(({text}) => ({type:'text', text})), isError: result.isError === true};
    } catch {
      return failure('Stax request failed or timed out. Check connectivity and the requested date range.');
    }
  });
  return server;
}
