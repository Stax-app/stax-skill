---
name: screen-stocks
description: Find, filter or rank US stocks in Stax Labs by financial measures today or on a past date, explain a screen or diagnose missing matches. Use for a screen without a performance simulation.
---

# Screen stocks

Translate the question into a date, universe, numerical rules and ordering for Stax Labs `screen_companies`. If a term like “quality” would materially change inclusion, ask for a definition or offer a concrete proxy. State any assumption. Do not turn a sector into proof of a company's business exposure.

- Use `as_of` for a historical date from 2021 onward. A current screen cannot reconstruct an earlier one. Multiple `groups` form a union.
- Use whole percentages. “Above 15%” means `gt` with 15. “At least 15%” means `gte` with 15. Separate thresholds from ordering. For the five largest qualifying companies, use `sort_by` of `market_cap`, descending, with `limit` 5.
- Report how many matched out of those considered and how many rows are shown. For a complete ticker list request, use `all_symbols`. Up to 50 detailed rows can be shown per request.

Summarize the result and identify the leading companies with the requested metric, figures-through dates and filing dates. Flag estimates, missing figures or stale coverage when relevant. The `older_figures` count covers the entire universe. If no stocks qualify, use each filter's pass and missing counts to explain why, without silently loosening the rules.

A screen shows eligibility. Run a historical test only when requested.
