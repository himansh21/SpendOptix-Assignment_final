# SpendOptix inventory explorer — Himansh Sharma
Open index.html directly in a modern browser. No dependencies, login or network required. Alternatively run `python -m http.server 8000` in this directory and open http://localhost:8000.

## Walkthrough
Load test brief, then inspect the leading properties and their offer details. The test uses strict rate-card CPM <250, OR for Hindi/English, metro share, women and 25–34, and a disclosed premium streaming proxy. Sort any column by clicking its header. Shortlist and export are local to the session.

## Data decisions
Original sample.csv is preserved; build.py creates data.json with explicit editorial profiles. Four repeated canonical names are grouped, not summed. Uncertain supply is hidden by default; unverified does not mean non-Indian. No numeric missing values were found. High rates are flagged in the method section rather than arbitrarily overwritten. Audience estimates are low confidence and not validated externally. Web video and OTT platform availability are provisional heuristics. Age shares are adult profiles; the source does not distinguish minors. No unique cross-property reach or guaranteed impressions are claimed. Income bands: Premium >=100000, Upper-Middle 60000–99999, Middle 30000–59999, Lower-Middle 15000–29999, Value <15000 INR monthly household income.

## Rebuild
Run `python build.py` to regenerate data.json and index.html directly from sample.csv and the documented profiles. The shipped index.html is already built.

## AI disclosure
ChatGPT assisted substantially with implementation, data profiling, documentation and QA assertions. Publisher verification remains outstanding; estimates should not be used as measured audience data.
