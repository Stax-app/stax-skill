<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-night.svg">
  <img src="docs/readme/hero-day.svg" width="100%" alt="Got a stock idea? See what it would have made. $10,000 from 2022 to 2025 became $16,898 by buying what was already going up, $15,200 in great businesses on the rise, and $14,274 in the S&P 500. Historical test.">
</picture>

<div align="center">

# Stax Labs MCP

**Research US companies and test stock ideas in Claude, ChatGPT, Cursor or VS Code.**<br>
Say it in plain English and see what $10,000 would have become, next to the S&P 500.

[![Add to Claude](https://img.shields.io/badge/Add_to_Claude-1F63E0?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Stax%20Labs&connectorUrl=https%3A%2F%2Fmcp.staxlabs.org%2Fresearch)
[![Add to Cursor](https://img.shields.io/badge/Add_to_Cursor-1F63E0?style=for-the-badge&logo=cursor&logoColor=white)](https://cursor.com/en/install-mcp?name=stax-labs&config=eyJ1cmwiOiJodHRwczovL21jcC5zdGF4bGFicy5vcmcvcmVzZWFyY2gifQ%3D%3D)
[![Add to VS Code](https://img.shields.io/badge/Add_to_VS_Code-1F63E0?style=for-the-badge)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522stax-labs%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%2F%2Fmcp.staxlabs.org%2Fresearch%2522%257D)

[![GitHub stars](https://img.shields.io/github/stars/Stax-app/stax-skill?style=flat&color=FFB42E&label=stars)](https://github.com/Stax-app/stax-skill/stargazers)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-listed-1F63E0)](https://registry.modelcontextprotocol.io/v0.1/servers?search=org.staxlabs)
[![Glama](https://img.shields.io/badge/Glama-listed-1F63E0)](https://glama.ai/mcp/servers/Stax-app/stax-skill)
[![License: MIT](https://img.shields.io/badge/license-MIT-0F8A55)](LICENSE)

[Ask](#ask-it-anything) · [Results](#see-what-it-bought) · [Connect](#connect) · [How it works](#no-peeking) · [FAQ](#faq)

</div>

## Ask it anything

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/ask-night.svg">
  <img src="docs/readme/ask-day.svg" width="100%" alt="Three questions asked in plain English, each answered with a chart of $10,000 against the S&P 500. All three finished ahead of it.">
</picture>
<br><br>

Copy one of these, or bring your own idea.

```text
Does buying what's already going up work?
```
```text
What if I'd put $10,000 in Apple, Nvidia and Costco in 2022?
```
```text
Which big US companies make a lot of money and owe almost nothing?
```
```text
Test my idea, then help me make it better.
```

## See what it bought

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/best-buys-night.svg">
  <img src="docs/readme/best-buys-day.svg" width="100%" alt="The four best buys in the test of what was already going up: Broadcom up 440%, Nvidia up 294%, Netflix up 113% and Meta up 99%.">
</picture>
<br><br>

Each result lists its recent trades: when it bought, what each one made and why it sold.

<details>
<summary><b>The exact tests in these pictures</b></summary>

<br>

Each starts with $10,000 in US companies worth over $10 billion, from January 3, 2022 to December 31, 2025.

| Idea | Rule | Ended at | Return |
|---|---|---:|---:|
| What's already going up | The 10 with the biggest 12-month rise | $16,898 | +69.0% |
| Great businesses on the rise | Return on capital above 15% and low debt, ranked half on that return and half on the 6-month rise | $15,200 | +52.0% |
| Great businesses with a stop loss | The 10 highest returns on capital, selling anything that falls 10% | $14,356 | +43.6% |
| S&P 500 | | $14,274 | +42.7% |

Each test looked at the 50 largest companies that fit and reviewed its list every quarter. Trades fill at the next day's opening price and cost 0.15%. Dividends and taxes are left out on both sides. The [full results](docs/readme/tests.json) include every setting, the worst falls and the data gaps.

</details>

> [!NOTE]
> We picked examples that did well. Many ideas don't, and past results don't predict future ones.

## Connect

The [Stax Labs plugin for Claude](plugins/stax-labs/README.md) includes six skills for reviewing paper strategies, getting started, researching companies, screening stocks, backtesting rules and testing a thesis. It uses the same connection as the hosted server below. You need a Stax account.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/connect-night.svg">
  <img src="docs/readme/connect-day.svg" width="100%" alt="Connect in three steps: add the address, sign in to Stax, ask your question.">
</picture>
<br><br>

```text
https://mcp.staxlabs.org/research
```

<details>
<summary><b>Claude</b></summary>

1. If Stax Labs is already connected, keep that connection. Otherwise, use **Add to Claude** above and sign in to Stax. You can also choose **Plugins → Add → Add custom connector** and enter the address above.
2. [Download the six skills](https://github.com/Stax-app/stax-skill/raw/refs/heads/main/downloads/stax-labs-skills.zip). Keep the ZIP intact.
3. Open [Upload a plugin](https://claude.ai/plugins/new/upload) in Claude, select the ZIP and choose **Upload**. The skills use your existing Stax Labs connection.
4. Start a new chat and ask “Use Stax Labs to find Chipotle’s filing about opening costs. Link the original report.”

</details>

<details>
<summary><b>Claude Code</b></summary>

For the six skills and the hosted tools together, run this in Claude Code.

```text
/plugin install stax-research --marketplace Stax-app/stax-skill
```

Then use `/mcp` to sign in. If you already configured the server manually, keep a single connection and add only the [skills](plugins/stax-labs/skills) to your personal skills directory.
</details>

<details>
<summary><b>ChatGPT</b></summary>

Turn on developer mode in ChatGPT's connector settings, add a connector with the address above and sign in.
</details>

<details>
<summary><b>Cursor and VS Code</b></summary>

Use the buttons at the top, then sign in when asked.
</details>

<details>
<summary><b>On your own computer, with an API key</b></summary>

This version uses the older tool names, `screen_stocks` and `backtest`. It needs Node 20.3 or later and a [Stax API key](https://staxlabs.org/docs/).

```sh
git clone https://github.com/Stax-app/stax-skill.git
cd stax-skill && npm ci --ignore-scripts
```

```json
{
  "mcpServers": {
    "stax-labs": {
      "command": "node",
      "args": ["/absolute/path/to/stax-skill/server.js"],
      "env": { "STAX_API_KEY": "your key" }
    }
  }
}
```
</details>

<details>
<summary><b>Legacy API skill and command line (can change account data)</b></summary>

These use the wider Stax API and can change your account, so approve each action.

```sh
mkdir -p ~/.claude/skills/stax && cp -i .claude/skills/stax/SKILL.md ~/.claude/skills/stax/   # Claude Code
mkdir -p ~/.agents/skills/stax && cp -i .agents/skills/stax/SKILL.md ~/.agents/skills/stax/   # Codex
cd cli && ./setup.sh && stax login
```
</details>

## No peeking

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/no-peeking-night.svg">
  <img src="docs/readme/no-peeking-day.svg" width="100%" alt="It can't peek at the future. Company reports stay locked until the day they were published.">
</picture>
<br><br>

A test that knows tomorrow's news always looks great. Stax chooses companies from the reports that were public on each day, then buys at the next day's opening price.

| Tool | What it does |
|---|---|
| `list_paper_strategies`, `get_paper_strategy` | Show current and paused strategies, rules and holdings |
| `get_paper_activity`, `explain_paper_performance`, `review_paper_portfolio` | Review trades, performance and overlap |
| `get_company_details`, `get_analyst_outlook` | Look up company information and analyst estimates |
| `compare_paper_change`, `review_paper_status_change` | Preview a rule change, pause or resume |
| `confirm_paper_review` | Handles your decision on the Stax card. Only the card can send it. |
| `test_rules` | Runs your idea through past prices and compares it with the S&P 500 |
| `screen_companies` | Finds companies that fit your idea, using 70 measures from sales growth to debt |
| `search` | Finds dated notes on data center power and restaurant expansion |
| `fetch` | Reads a matching note and links to its original publication |

## FAQ

<details>
<summary><b>Can it trade my money?</b></summary>

Sign in with the same Stax account as the app. With paper access you can review holdings, rules, performance and trades. Compare changes over one or three years. In supported chats, use the Stax card to approve a paper copy, pause or resume. A copy uses one paper slot and leaves the original unchanged. The connector cannot trade real money or access a live brokerage account. The separate legacy CLI has broader permissions.
</details>

<details>
<summary><b>How far back does it go?</b></summary>

Company screens go back to 2021. The examples here start in January 2022.
</details>

<details>
<summary><b>Where does the data come from?</b></summary>

Company filings and daily prices. Each result lists anything that was missing. Historical figures can be revised.
</details>

<details>
<summary><b>What does Stax see?</b></summary>

The search terms, record IDs, tickers, rules and dates your assistant sends to the tool. Your assistant gets the result back.
</details>

<div align="center">
<br>

**Got an idea? [Test it.](#connect)**

[Website](https://staxlabs.org) · [Support](https://staxlabs.org/support) · [Privacy](https://staxlabs.org/privacy) · [Terms](https://staxlabs.org/terms)

</div>
