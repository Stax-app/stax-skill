# Stax Labs for Claude

Sign in with the same Stax account as the app. With paper access you can review holdings, rules, performance and trades. Compare changes over one or three years. In supported chats, use the Stax card to approve a paper copy, pause or resume. A copy uses one paper slot and leaves the original unchanged. The connector cannot trade real money or access a live brokerage account.

Find a company filing, screen US stocks on a past date or compare an investment idea with the S&P 500. Stax shows which information was available at the time and how much of the market the test covered.

## Connect

In **Claude on the web**, [download the six skills](https://github.com/Stax-app/stax-skill/raw/refs/heads/main/downloads/stax-labs-skills.zip) and [upload the ZIP](https://claude.ai/plugins/new/upload) alongside your existing Stax Labs connection. If you need the connector, follow the [setup guide](https://github.com/Stax-app/stax-skill#connect).

In **Claude Code**, run the following command, then use `/mcp` to sign in with a Stax account.

```text
/plugin install stax-research --marketplace Stax-app/stax-skill
```

The Claude Code plugin connects to the hosted Stax Labs server over HTTPS. It requires no local API key. If you already use the Stax Labs connector, you can add just the skills to that setup.

Choose **Screen stocks** for financial screens and company records. Choose **Run historical tests** for backtests. Enable both for a combined analysis. To revoke access, open [Stax connections](https://mcp.staxlabs.org/connections).

## Try a question

| Skill | Example |
|---|---|
| [Paper strategies](skills/paper-strategies/SKILL.md) | Which paper strategies hold the same stocks? |
| [Get started](skills/get-started/SKILL.md) | What can I do with Stax Labs? |
| [Research a company](skills/research-company/SKILL.md) | Why did Chipotle say new restaurants cost more to operate at first? Show the filing. |
| [Screen stocks](skills/screen-stocks/SKILL.md) | Which US technology companies had a return on equity above 15% on January 2, 2024? Show the five largest. |
| [Backtest rules](skills/backtest-rules/SKILL.md) | How did $10,000 split equally between Apple and Microsoft perform in 2025 with monthly rebalancing? |
| [Test a thesis](skills/test-thesis/SKILL.md) | Which of AES and Caterpillar had documented data center ties before January 2022? Test the qualifying names in equal weights for 2022. |

## Understand the results

The source collection covers selected records about data center power and restaurant expansion. Each note links to the original publication. A missing note leaves the question open.

Screens can match more companies than a single backtest covers. Each simulation prices up to 50 candidates and can hold up to 30 stocks at a time. Check the dates, assumptions and exclusions alongside the result. Historical returns are hypothetical and do not predict future performance.

Your chat may retain returned strategy data. Send only the companies, dates and rules needed for your question. See [privacy](https://staxlabs.org/privacy) and [support](https://staxlabs.org/support).
