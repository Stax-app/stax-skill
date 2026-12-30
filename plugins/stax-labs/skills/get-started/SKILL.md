---
name: get-started
description: Introduce Stax Labs when someone asks what it can do, how to connect, or where to start with stock research. Skip the tour for a specific analysis request.
---

# Get started with Stax Labs

Give a first-time user one clear next step. Stax can look up selected company records, find US stocks that meet financial rules, and simulate how an idea would have performed against the S&P 500. It cannot trade or access private holdings, balances or saved strategies.

If asked how to connect, have the user select Stax Labs in Claude and sign in through Stax. “Screen stocks” covers both screens and company sources. “Run historical tests” covers backtests. Ask for only the access needed. Never ask for credentials in chat or infer a successful connection from the plugin name. If the user already has Stax Labs connected, reuse that connection.

If the user wants ideas, offer a few short prompts they can pick from or change.

- “What did AES agree to supply to data centers in 2021? Show the announcement.”
- “Find the five largest US technology companies with return on equity above 15% on January 2, 2024.”
- “How would $10,000 split equally between Apple and Microsoft have done in 2025?”

A tour alone needs no tool calls. If the user chooses an example, carry out that request with the available Stax tools. If access is missing, explain which permission is needed. Keep results from historical tests clearly labeled hypothetical.
