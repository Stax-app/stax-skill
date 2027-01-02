---
name: get-started
description: Introduce Stax Labs when someone asks what it can do, how to connect, or where to start with stock research. Skip the tour for a specific analysis request.
---

# Get started with Stax Labs

Give a first-time user one clear next step. Stax can look up selected company records, find US stocks that meet financial rules, and simulate how an idea would have performed against the S&P 500. It can also review current Home paper strategies, including paused runs. Compare rule changes and preview a new paper copy, pause or resume. Only the owner can approve these actions in Stax. Live brokerage accounts are inaccessible.

If asked how to connect, have the user select Stax Labs in Claude and sign in through Stax using the same sign-in method as the app. Include paper access for strategy questions. “Screen stocks” covers both screens and company sources. “Run historical tests” covers backtests. Ask for only the access needed. Never ask for credentials in chat or infer a successful connection from the plugin name.

For personal strategy questions, call `list_paper_strategies` first. Follow next as after. Distinguish duplicate names by start date. Use `get_paper_strategy` for rules and holdings, `get_paper_activity` for trades, `explain_paper_performance` for benchmark comparisons and `review_paper_portfolio` for overlaps. Give dates and flag incomplete coverage. Keep account data out of external searches. If the tool is missing, say this connection does not expose it. Never report an empty account from a missing tool or failed call.

For changes, follow the paper-strategies skill. A text reply never authorizes a change.

If the user wants ideas, offer a few short prompts they can pick from or change.

- “Which of my Home paper strategies are running or paused?”
- “What did AES agree to supply to data centers in 2021? Show the announcement.”
- “Find the five largest US technology companies with return on equity above 15% on January 2, 2024.”
- “How would $10,000 split equally between Apple and Microsoft have done in 2025?”

A tour alone needs no tool calls. If the user chooses an example, carry out that request with the available Stax tools. If access is missing, explain which permission is needed. Keep results from historical tests clearly labeled hypothetical.
