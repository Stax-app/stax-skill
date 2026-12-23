# Example: the climbing shoes everyone is waiting for

> **Synthetic example.** Ledgeline is a made-up brand, and every result and time below is invented. Nothing here came from Stax or a real market.

**User:** All three climbing gyms near me have a waiting list for Ledgeline shoes, and nobody is discounting them. Is there a trade in it? Use Stax.

**Assistant:** Do you know who owns Ledgeline, and when did you notice this?

**User:** No idea who owns it. I noticed on December 14, 2026.

**Assistant:** Then I won't guess a ticker. I can test the general idea: do companies that sell stock quickly at high margins do better than others their size? I'd run one screen and three backtests, from January 3, 2022 to December 31, 2025, with 0.15% in costs. OK to run?

**User:** Yes.

The assistant makes the four calls in [example.json](example.json), in order, then writes this draft.

---

# Fast sellers with pricing power: research draft, not reviewed

**Result:** The test doesn't support the idea. It returned 24.0%, behind both the same strategy without the idea (27.5%) and the S&P 500 (30.1%).

**Observed:** Waiting lists and no discounts for Ledgeline shoes at three gyms, seen by the user on December 14, 2026. No published source.

**Hypothesis:** Companies that sell stock quickly without cutting prices do better than others of similar size. It fails if these filters don't beat the baseline.

**Company:** Unknown. Ledgeline may be private or part of a larger company.

## Rules

| Rule | Stands in for |
|---|---|
| `inventory_turnover` at least 6 | Products sell quickly |
| `gross_profit_margin` at least 40% | Customers accept the price |
| `market_cap` at least $2 billion | Large enough to trade; also in the baseline |

It holds up to 10 companies in equal amounts, chosen by 6-month price rise and reviewed quarterly. There are no stop losses. A 35% maximum drawdown setting applies to every run.

## Every run

All start with $10,000 and cover January 3, 2022 to December 31, 2025. The screen used January 3, 2022 and found 12 companies, enough to fill 10 places.

| Run | UTC time | Commission + slippage | Return | Worst fall | Trades |
|---|---|---|---:|---:|---:|
| Candidate | 2026-12-15 14:02 | 0.10% + 0.05% | 24.0% | 22.4% | 96 |
| Baseline, size rule only | 2026-12-15 14:03 | 0.10% + 0.05% | 27.5% | 20.9% | 88 |
| Candidate, higher costs | 2026-12-15 14:04 | 0.20% + 0.10% | 21.2% | 23.1% | 96 |
| S&P 500, returned with each run | | | 30.1% | 24.6% | |

All four planned calls ran, with no extra tests.

## What this can't show

- It tested a general rule on past prices. It says nothing directly about Ledgeline, and the waiting lists came after the test ended.
- Three gyms in one area may not reflect wider demand. A waiting list can also mean a supply problem.
- The thresholds of 6 and 40% are judgment calls. Trying others until one wins would not be evidence.
- Four years and 96 trades are a small sample.
- Costs are estimates. Taxes and dividends are left out. Missing or revised company data could change the result.

## What would change my mind

Finding out who owns Ledgeline and how much of their sales it makes up, then seeing faster sales in their next company report.

**Exact calls:** [example.json](example.json)

**Owner review:** [ ] Not reviewed. This is a local draft. It isn't saved to Stax, and no order was placed.
