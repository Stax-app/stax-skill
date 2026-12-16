#!/usr/bin/env node
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { createServer } from './adapter.js';

await createServer(process.env.STAX_API_KEY).connect(new StdioServerTransport());
