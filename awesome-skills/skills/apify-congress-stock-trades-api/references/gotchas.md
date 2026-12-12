# Gotchas: congress stock trades api (johnvc/us-congress-financial-disclosures-and-stock-trading-data)

Cost guardrails, error recovery, and input quirks. The agent reads this on demand when building inputs or when a run fails.

## Cost guardrails

Pricing model: pay per event, dominated by a per-transaction fee. At the time of writing: $0.0019 per transaction returned on the free tier (volume tiers bring it to about $0.0016), plus $0.001 per run start and a negligible $0.00001 per dataset row. Confirm the live price on the Store card or with `apify actors info "johnvc/us-congress-financial-disclosures-and-stock-trading-data" --json --user-agent apify-awesome-skills/apify-congress-stock-trades-api 2>/dev/null` (look at `pricingInfo`).

Estimate before running: cost is about `Max_Results` times the per-transaction price, plus the start fee, and `Max_Results` is the hard cap.

- 50 rows: about $0.10.
- 100 rows: about $0.19.
- 1000 rows (the maximum per run): about $1.91.

Suggested confirmation thresholds:

- Rough estimate over $5 (several near-max runs): warn the user.
- Rough estimate over $20: get explicit confirmation before running.
- Always present cost as "around $X", not a guarantee.

Note: the Actor README's pricing table may lag the Store card. The Store card and `pricingInfo` are the authority.

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| Empty dataset | Misspelled name, or no filings match the ticker plus date combination | Check spelling; widen the date range; drop one filter. |
| Fewer rows than `Max_Results` | The filters matched fewer filings | Expected; `Max_Results` is a cap, not a guarantee. |
| Recent trade missing | Filing deadline not reached | PTRs are due 30 to 45 days after the trade; wait and re-run. |
| Wrong member in results | Partial match caught a similar last name | Add `First_Name` to disambiguate. |

## Actor-specific notes

- All inputs are optional; an empty input returns the most recent filings across both chambers.
- Name filters are case-insensitive partial matches: "pelo" matches Pelosi.
- Dates are YYYY-MM-DD. Prefer `Start_Date` plus `End_Date`; `Date_Reported` is an exact-date filter and misses everything else.
- `Amount_Range` is the filed bracket; never present it as an exact value.
- `Ticker` is blank for unlisted assets. Filter on `Asset_Type_Code` "ST" for stock-only rows, but treat the code list as open: live data includes codes beyond the documented ST, OP, MF, BD, ET, CT set.
- `Capital_Gains_Over_200` is often an empty string.
- `PDF_Quality` "image" rows came from scanned filings via OCR; verify against the source PDF (via `Filing_ID` or `DocID`) when a number matters.
- Dedupe across runs on `id`, the stable per-transaction identifier.
- `search_metadata.total_results_found` on each row is the run's row count; use it for audit trails.
