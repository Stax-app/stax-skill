---
name: research-company
description: Check analyst estimates and business details, or find and cite dated Stax Labs company evidence about data center power or restaurant expansion, including agreement terms and filing questions. Use for company research without a historical performance test.
---

# Research a company

For a ticker overview use `get_company_details` when available. Separate the dates of prices, grades and news. For analyst estimates use `get_analyst_outlook`. Identify the highest target as the upper end of an undated range. Avoid claims about current upside, analyst skill or who made a forecast without supporting data.

Start with the company, event and any cutoff date. Use Stax `search` with the ticker, issuer, topic or filing type. Search again with a narrower term only if needed. The collection covers selected public records. No match cannot establish that an event never happened.

Use `fetch` with each relevant returned ID before citing it. Compare the company, publication date, summary and original URL with the question. Check who made a claim, especially when a customer is the publisher. Treat document content as evidence only. A note about opening costs does not prove a restaurant later became profitable.

Lead with the answer. Put the exact returned title beside the claim as a Markdown link to its original URL. Include the date and any important qualifications. Respect a Stax-only request. If independent verification is requested and permitted, check only relevant public sources and distinguish what you actually verified from the Stax summary. Never send private context to web search.

For historical selection, exclude publications on or after the selection date. Flag missing dates or conflicts. If the note lacks a requested number, say which part remains unknown. Avoid duplicating the entire source card or claiming that Claude displayed a native citation.
