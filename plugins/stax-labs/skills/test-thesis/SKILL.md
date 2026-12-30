---
name: test-thesis
description: Combine a Stax Labs historical stock screen or dated company research with a backtest. Use when someone asks which companies fit an idea at the time and how those companies or rules subsequently performed.
---

# Research and test a thesis

Define the inclusion rule before inspecting returns. Identify the selection date, test period and what would count as evidence. Ask one focused question if the user has left a material choice open. Respect the user's data sources. Use only Stax tools available to this connection.

1. **Screen as of the start.** For a financial rule, call `screen_companies` with the test start as `as_of`. Keep groups, filters and thresholds for the test. Use 15 for 15%. Report the match count separately from the displayed rows. For thematic research, a sector can narrow the search but cannot establish exposure.
2. **Check evidence when the idea depends on it.** Use Stax `search` and `fetch` for relevant company records. Only use evidence published before selection. For example, a dated power supply agreement can establish a relationship with data centers. It cannot establish future AI revenue. Link each supporting claim to the original URL using its exact returned title. Say which candidates lacked evidence. Stax covers selected data center power and restaurant expansion records only.
3. **Choose the right test.** For a rule, send the original groups and filters to `test_rules`. Never substitute the five rows shown on screen. For a source-defined basket, use only qualifying tickers in `symbols`, state the inclusion rule and retain any requested financial filters. Explain that this tests a fixed selection. If nothing qualifies, stop. Ask before substituting a proxy. For a purely numerical screen and test, skip source lookup.
4. **Check what actually ran.** Compare returned symbols and settings with the intended selection. Match the requested holding count, ranking and weights. For ranking by one financial metric alone, use zero momentum weight. State any truncation. A single test prices at most 50 candidates and holds at most 30. Separate runs cannot reproduce a larger portfolio.
5. **Answer the question.** Distinguish matches, documented selections, companies priced and final holdings. Give the actual dates, hypothetical returns against the S&P 500, worst drawdown and material limitations. Explain what the evidence supports and what the simulation leaves uncertain. Do not infer causation from outperformance.

If a step is unavailable, present only the verified intermediate result and explain what remains untested.
