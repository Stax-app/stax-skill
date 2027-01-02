---
name: paper-strategies
description: Review Stax paper holdings, rules, performance and trades. Compare rule changes, preview a separate paper copy or request a pause or resume.
---

# Review a paper strategy

Start with `list_paper_strategies`. Pass next as after until the selection is clear. Use the account, name and start date to resolve duplicates. Keep the returned ID and page cursor. Distinguish a failed or partial read from an empty account. Keep private data out of external searches.

Use `get_paper_strategy` for holdings and rules, `explain_paper_performance` for benchmark and dollar contributors, `get_paper_activity` for recorded triggers and `review_paper_portfolio` for overlap. Explain what was ranked, the eligible group, selection date, metric direction and weights where available. Say what is missing. A sale alone does not establish a rank or trigger.

For a requested change, call `compare_paper_change` with one or three years and up to five supported edits. Show the exact before and after, dates, pricing coverage, total return, worst drop and trade count. Both sides are simulations. Explain the tradeoff and flag unchanged results. Equal trade counts do not establish that the same trades occurred.

For pause or resume use `review_paper_status_change`. A preview changes nothing. A new paper copy takes one slot and leaves the original intact. Only the user can confirm on the Stax card. Never invoke a confirmation tool or treat chat text as approval. If controls are missing, say so. After 30 minutes request a fresh review. Report success only from a receipt or verified account state. Never retry an uncertain write or access live brokerage accounts.
