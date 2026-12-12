# Actor index: congress stock trades api

The primary Actor for this skill, plus the financial-data Actors worth chaining when a task needs more than the disclosures. The agent reads this after `SKILL.md` to pick the right Actor for a specific user intent.

| Platform | User intent | Actor ID | Tier | Notes |
|----------|-------------|----------|------|-------|
| House and Senate PTR filings | Query disclosed Congress trades by member, ticker, or date range | `johnvc/us-congress-financial-disclosures-and-stock-trading-data` | community | Pay per transaction returned. Inputs: `First_Name`, `Last_Name`, `Stock_Symbol`, `Start_Date`, `End_Date`, `Date_Reported`, `Max_Results` (1 to 1000). All optional. One flat row per PTR transaction line. |

## Chain with other financial-data Actors

| User intent | Actor ID | Notes |
|-------------|----------|-------|
| Earnings transcripts and SEC 8-K filings for a ticker Congress traded | `johnvc/earnings-call-transcript-api` | Line up filings against the trade dates. |
| Quotes and market data for the tickers in the results | `johnvc/google-finance-api` | Feed `Ticker` from a disclosure row into it. |
| News around a member or a legislative event | `johnvc/GoogleNewsAPI` | Query by member name plus the trade window. |

## How to extend

1. Search candidates: `apify actors search "congress trades" --json --limit 20 2>/dev/null`
2. Fetch the input schema: `apify actors info "johnvc/us-congress-financial-disclosures-and-stock-trading-data" --input --json 2>/dev/null`
3. Add a row above with the user intent that should trigger it.

Note: `Tier` here is `community` because these are third-party Actors published by John Cole on the Apify Store, not Apify-maintained Actors.
