# Stax Labs

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-stax-app-stax-skill-427220b4/badge.svg)](https://www.tensorblock.co/mcp/servers/github-stax-app-stax-skill-427220b4)

**Which stocks matched my rule on a given day? What would have happened if I had followed that rule every month?**

Ask both questions in your AI assistant. The Stax Labs MCP server screens stocks by financial criteria and tests portfolio rules against historical data. Review the assumptions, simulated trades and drawdown before drawing conclusions.

[Try the interactive guide](https://stax-mcp.staxvest.workers.dev/guide/) · [Connect locally](#local-setup) · [Use the hosted connector](#hosted-setup) · [Agent skills and CLI](#agent-skills-and-cli)

![Eleven-second animated tour of the stock screen, historical test setup and live tool catalog](https://raw.githubusercontent.com/Stax-app/stax-skill/main/docs/media/stax-mcp-walkthrough.gif)

[Watch with playback controls](https://stax-mcp.staxvest.workers.dev/guide/#walkthrough) · [Local MCP server on Glama](https://glama.ai/mcp/servers/Stax-app/stax-skill) · [Hosted connector on Glama](https://glama.ai/mcp/connectors/org.staxlabs/stax-research)

## Try it without an API key

Open the [guide](https://stax-mcp.staxvest.workers.dev/guide/#examples), choose **Live catalog** and click **Check live tools**. The guide asks the hosted service which tools it provides. You can also inspect the [schemas](https://github.com/Stax-app/stax-skill/blob/main/tools.json) directly.

![Live catalog check showing both tools and their read-only annotations](https://raw.githubusercontent.com/Stax-app/stax-skill/main/docs/media/live-catalog.jpg)

| Question | Tool | What to inspect |
|---|---|---|
| Which companies met my criteria? | **Screen Stocks** (`screen_stocks`) | Date, units, matching companies and coverage |
| How did my rules behave over time? | **Backtest a Strategy** (`backtest`) | Assumptions, equity curve, simulated trades and drawdown |

Both tools require a Stax Labs API key to run. The MCP server cannot save strategies, start paper portfolios or place orders. The images show the guide and tool discovery. The examples below illustrate inputs, with no performance claims.

## Local setup

Use this option for a client that launches a local MCP process over standard input and output. You need Git, Node.js 20.3 or later and npm. Node 22 is a good starting point.

```sh
git clone https://github.com/Stax-app/stax-skill.git
cd stax-skill
npm ci --ignore-scripts
npm test
npm run check:live
node -p "process.execPath"
node -p "require('node:path').resolve('server.js')"
```

The last two lines print the absolute paths to Node and the server. Replace both paths in your client's MCP configuration. This example uses the `mcpServers` format.

```json
{
  "mcpServers": {
    "stax-labs": {
      "command": "/absolute/path/to/node",
      "args": ["/absolute/path/to/stax-skill/server.js"]
    }
  }
}
```

1. Restart the client and check for **Screen Stocks** and **Backtest a Strategy**. You can do this offline.
2. Set `STAX_API_KEY` in the server process environment through your client's secret settings. For help obtaining API access, see the [API guide](https://staxlabs.org/docs/) or [contact Stax Labs](https://staxlabs.org/support).
3. Restart the process after changing the key. Approve a screen using the prompt below. Running tools can count toward your account limits.

### Docker

```sh
docker build -t stax-labs-mcp .
docker run --rm -i -e STAX_API_KEY stax-labs-mcp
```

Set the variable in the launching environment first. Keep stdin open with `-i`. The process waits for MCP messages and has no browser port. A quiet terminal is normal.

## Hosted setup

For clients supporting Streamable HTTP with secure custom headers, skip the local process.

1. Add a remote MCP server named **Stax Labs**.
2. Enter `https://stax-mcp.staxvest.workers.dev/research`.
3. In secure settings set the `Authorization` header to `Bearer` followed by a space and your Stax API key. Never paste it into chat or a public config.
4. Check the two tool names. If the client only supports OAuth for remote servers, use a compatible local client instead.

To check discovery from a terminal without sending credentials, run

```sh
curl -fsS https://stax-mcp.staxvest.workers.dev/research \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Walkthrough • from a screen to a strategy

### 1. Define the stock universe

> Use Stax Labs to find stocks with a market cap above $10 billion on June 30, 2025. Show the date used, count the matches and flag missing coverage.

![A dated stock screen translated from plain English to JSON](https://raw.githubusercontent.com/Stax-app/stax-skill/main/docs/media/stock-screen.jpg)

The arguments for `screen_stocks` use dollars. A strict `gt` filter excludes a company exactly at the threshold.

```json
{
  "filters": [{"metric": "market_cap", "operator": "gt", "value": 10000000000}],
  "asOfDate": "2025-06-30"
}
```

For a follow-up, ask which companies drop out when the threshold rises to $20 billion. Keep the date fixed so the comparison isolates one change.

### 2. Make the historical rules explicit

> Test a monthly strategy for companies above $10 billion in market cap from January 2 to June 28, 2024. Before running it, ask me about ranking, number of holdings, position sizes, exits, trading costs and starting capital. Show the final rules for approval.

![Backtest setup showing dates and the assumptions to confirm](https://raw.githubusercontent.com/Stax-app/stax-skill/main/docs/media/historical-test.jpg)

A list from June 2025 would introduce hindsight into a 2024 test. Ask how the eligible universe was reconstructed on each decision date and what data was available then. Check whether the universe includes delisted companies to assess survivorship bias. Ask how splits and dividends affect historical prices. Flag any assumption the data cannot confirm.

`backtest` takes `strategy`, `startDate` and `endDate`. Set `initialCapital` explicitly for comparisons. Use `fields` set to `metrics` for a compact summary or `full` to inspect simulated trades and the equity curve. See the [strategy examples](https://github.com/Stax-app/stax-skill/blob/main/.claude/skills/stax/SKILL.md) for rule structures.

### 3. Challenge the result

> Keep the same dates and rules. Double the slippage assumption and rerun. Compare drawdown, trade count and ending value in a table. Flag any other inputs that changed and explain what this test cannot establish.

Historical simulations depend on data coverage, timing and modeled costs. They do not establish future returns. These prompts are educational examples.

## Agent skills and CLI

The optional skill and CLI use the broader Stax API. They can include account-changing commands. Review the [skill](https://github.com/Stax-app/stax-skill/blob/main/.agents/skills/stax/SKILL.md) and approve actions individually. Installing them is optional for MCP users.

From the repository root, choose the appropriate skill.

```sh
# Claude Code
mkdir -p ~/.claude/skills/stax
cp -i .claude/skills/stax/SKILL.md ~/.claude/skills/stax/

# Codex
mkdir -p ~/.agents/skills/stax
cp -i .agents/skills/stax/SKILL.md ~/.agents/skills/stax/
```

Start a new session and ask the agent to use the Stax skill. To add the optional global `stax` command, review [setup.sh](https://github.com/Stax-app/stax-skill/blob/main/cli/setup.sh) first.

```sh
cd cli
./setup.sh
stax login
stax whoami
stax --help
stax logout
```

The CLI has a separate login. The stdio server only reads `STAX_API_KEY` and never reads CLI credentials.

## Troubleshooting

| Symptom | What to check |
|---|---|
| No tools appear | Check absolute paths, Node version and `npm ci`. Use `node server.js` directly so npm banners stay out of the protocol stream. |
| Tools appear but calls fail | Discovery works without credentials. Check the server environment or hosted authorization header and account access. |
| Empty screen | Check the date, units and operator. Remove one condition at a time. Missing data is different from zero. |
| Slow test or rate limit | Wait before retrying. Try a shorter period and `fields` set to `metrics`. |
| Duplicate tools | Enable one connection per client, hosted or local. |
| Catalog mismatch | Run `git pull --ff-only`, repeat `npm ci --ignore-scripts` and `npm run check:live`. Report remaining differences without secrets. |

## How the server works

The MCP SDK handles initialization, cancellation and stdio framing. Tool discovery reads a local schema snapshot. The adapter validates arguments against that schema and forwards only the selected research tool and its arguments to the fixed Stax HTTPS endpoint. The nested strategy object is validated by the service. Requests time out after 55 seconds. Redirects are disabled.

Tool inputs leave your machine when you run a tool. Results return to your AI client. Keep personal details out of research prompts. To disconnect, remove the configuration, stop the process and revoke any key you no longer need.

### Contributing

Run `npm test` for the offline SDK client handshake, simulated tool calls and error cases. Run `npm run check:live` to compare the entire local catalog to public discovery without executing a screen or backtest. Review any schema changes manually. Include a sanitized reproduction for issues. Keep keys, account records and private portfolios out of GitHub.

[Source](https://github.com/Stax-app/stax-skill/blob/main/adapter.js) · [Tests](https://github.com/Stax-app/stax-skill/tree/main/test) · [Stax Labs](https://staxlabs.org/) · [Support](https://staxlabs.org/support) · [Privacy](https://staxlabs.org/privacy) · [Terms](https://staxlabs.org/terms) · [MIT license](https://github.com/Stax-app/stax-skill/blob/main/LICENSE)
