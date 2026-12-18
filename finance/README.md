# Finance

This repo is public. Real numbers go in `finance/private/` (git-ignored) or a private Google Sheet. Commit only templates and anonymised summaries.

## Monthly tracking (`finance/private/YYYY-MM.csv`)
Columns: `month, revenue_actual, recurring_revenue, project_revenue, direct_costs, tool_costs, ad_spend, other_costs, gross_profit, gross_margin_pct, invoices_outstanding, cash_in_bank, hours_billable, hours_total`

## Forecast (`finance/private/forecast.csv`): always separate from actuals
Columns: `month, scenario (low/base/high), projects, avg_project_value, retainers, avg_retainer, forecast_revenue, assumptions`

## Unit economics to track
- Effective day rate per project = fee / actual days (target ≥ £350).
- Customer acquisition cost = (tools + ads + outreach hours × internal rate) / new clients.
- Lifetime value = avg monthly retainer × avg months retained + project fees.
- Break-even = monthly fixed costs / average gross margin per project.

## Invoices
Use Studio `skills/business-ops/scripts/bizdocs.py` (quote, invoice, ledger). Founders check and send every invoice. Keep the ledger CSV in `finance/private/`.

## Current status (2026-12-18)
No financial records exist. No actuals, no costs recorded. See `memory/open-questions.md` 2, 6 and 14.
