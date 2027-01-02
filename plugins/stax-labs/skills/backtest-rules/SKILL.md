---
name: backtest-rules
description: Simulate a specified US stock basket or investing rule in Stax Labs, compare hypothetical returns with the S&P 500, or rerun a previous backtest with one change. Use when no separate screening or source investigation is needed.
---

# Backtest rules

For edits to an existing paper strategy, use the paper-strategies workflow so both simulations share the original inputs.

Use `test_rules` for a specified basket or rule. Establish a start date, end date and investable universe. Ask for a missing start or an ambiguous rule that changes the test. An omitted end runs to the latest closed day. One test spans up to five years.

- For a named basket, use `symbols` and set the requested weighting and holding count. A two-stock equal split needs two holdings and equal weighting. Distinguish periodic rebalancing from buying once and never trading. Do not silently approximate a request for one with the other.
- For a rule, carry its groups and filters directly. Percentages use whole numbers. Set `momentum_weight` to 0 for ranking solely by a financial measure. Selection review and weight rebalancing are separate settings.
- Use the requested capital. State defaults that affect the answer. One run prices up to 50 companies and holds up to 30. Never combine separate runs as if they were a single portfolio.

Lead with the hypothetical ending value and total return versus the same-period S&P 500 benchmark. Express the difference in percentage points. Include actual test dates, worst peak-to-trough decline, matched and tested counts, final holdings count, and material gaps or assumptions. Use the returned figures, since the chart samples only some days. Avoid annualizing a short period or forecasting future results.

For a follow-up, copy the returned `settings` and change only what the user requested. Disclose differences in dates or data that affect comparability. If the test fails, explain the issue without inventing performance.
