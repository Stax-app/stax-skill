# Vibe trading with Stax

Notice something in the real world, tell Claude or Codex, and get back a tested idea you can review. It's research on past prices. Nothing is bought or sold.

## Hosted MCP and local adapter

For the hosted MCP, connect using the address in the README and inspect the discovered tools and their input schemas. The hosted server can expose different tool names and more capabilities than the local adapter. Apply the same research sequence (observation, hypothesis, pre-specified test, baseline, limitations, reviewable draft), but only call tools that are actually discovered and whose capabilities match the task. The concrete payloads and automated tests below target the local adapter; the hosted service has not been tested by them.

## Set up (local adapter)

1. Connect the local Stax server, `server.js`, using the API key steps in the [README](../README.md#connect).
2. From the repository folder, copy the skill:

```sh
# Claude Code
mkdir -p ~/.claude/skills && cp -Ri skills/stax-vibe-trading ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills && cp -Ri skills/stax-vibe-trading ~/.agents/skills/
```

3. Restart the client and check that it lists `screen_stocks` and `backtest`.

This skill is separate from the `stax` skill in the README, which can change your account.

## Try it

```text
Every gym near me has a waiting list for the same climbing shoes. I noticed this week.
Use Stax to turn that into an idea I can review.
```

The assistant asks about anything missing, shows you the rules and waits for a yes. It then runs one screen and three backtests: your idea, the same strategy without your idea, and your idea with higher costs. You get a local draft with every result, good or bad.

See a [finished example](../skills/stax-vibe-trading/example.md), made with synthetic data.

## What it can't do yet

- Test a company by name. The two tools document no ticker input.
- Measure the trend itself, such as queues or social posts. It tests a related company measure instead.
- Save a strategy to Stax, watch for changes, start paper trading or place orders.

## Proposed tools

**None of these exist.** They are suggestions for the Stax team, and assistants must not call them. `tools.json` is unchanged because it must match the live server.

### 1. `backtest_symbols`: test named companies

This is the main gap. "I think it's this company" is where many of these ideas start.

- **Input:** `symbols` (1 to 50 tickers), `weighting` (`equal`), `rebalanceFrequency` (`never`, `monthly`, `quarterly`), `startDate`, `endDate`, `initialCapital`, `tradingCosts` (`commission`, `slippage`, both required), `benchmark` (a ticker).
- **Output:** return, worst fall and trades for the test and the benchmark; the settings used; the data date; and `unresolved`, listing any ticker that was unknown, renamed, delisted or missing prices. It must not drop these silently.
- **Permission:** the existing research key. Read-only, with no account access.

### 2. `describe_research_inputs`: list what can be tested

The current tools don't list metric names, and `strategy` accepts any object, so a misspelled rule isn't caught locally.

- **Input:** none.
- **Output:** each metric's name, unit, meaning and first available date; exact percentile meaning; the full `strategy` schema with its version; and the benchmark used.
- **Permission:** the existing research key. Read-only, with no account data.

### 3. `save_research_draft`: keep a reviewed draft

- **Input:** `title`, `observation` (text and date), `hypothesis`, `strategy`, `runs` (the arguments and result of each), `limitations`, `idempotencyKey`.
- **Output:** `draftId`, `createdAt`, a private `url`, and `status`, which is always `unreviewed`.
- **Permission:** a separate `drafts:write` permission, off by default and not included in research keys. The client must show the full draft and get approval for each save. It can't publish, deploy, start paper trading or reach a broker. Only the owner can mark a draft reviewed, in Stax and not through an assistant.

No order-placing tool is proposed.
