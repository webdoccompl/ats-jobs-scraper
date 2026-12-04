# ATS Jobs Scraper & Company Hiring Signals (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio)

Get **every open job from a company's own careers page** and a **hiring summary per company** (open roles, new and closed roles since the last run, top departments and locations) for any list of companies.

This repository has ready-to-use inputs and API examples for the hosted scraper on Apify:

**▶ [Company Hiring Signals & ATS Jobs Scraper on Apify](https://apify.com/webdoc/company-hiring-signals)**

No proxies, no browser, no API keys from the ATS vendors. You give names, websites or job board URLs; the Actor finds the ATS and returns clean JSON, CSV or Excel.

## Supported applicant tracking systems

| ATS | Input you can use | Public endpoint the data comes from |
|---|---|---|
| Greenhouse | `greenhouse:stripe`, `https://job-boards.greenhouse.io/stripe` | `boards-api.greenhouse.io/v1/boards/{slug}/jobs` |
| Lever | `lever:spotify`, `https://jobs.lever.co/spotify` | `api.lever.co/v0/postings/{slug}` |
| Ashby | `ashby:openai`, `https://jobs.ashbyhq.com/openai` | `api.ashbyhq.com/posting-api/job-board/{slug}` |
| Workable | `workable:huggingface` | `apply.workable.com/api/v1/widget/accounts/{slug}` |
| SmartRecruiters | `smartrecruiters:wise` | `api.smartrecruiters.com/v1/companies/{slug}/postings` |
| Recruitee | `https://{company}.recruitee.com/` | `{company}.recruitee.com/api/offers/` |
| Personio | `https://{company}.jobs.personio.de/` | `{company}.jobs.personio.de/xml` |

Not sure which ATS a company uses? Pass the website (`figma.com`) or just the name (`Databricks`). The Actor scans the careers page for ATS links and otherwise tries the name on every ATS.

## What a real run returns (4 December 2026)

Fintech companies, hiring summary only:

| Company | ATS | Open jobs | New in 7 days | New in 30 days | Remote share |
|---|---|---:|---:|---:|---:|
| Stripe | Greenhouse | 752 | 34 | 200 | 0.16 |
| Wise | SmartRecruiters | 401 | 91 | 219 | 0.01 |
| Coinbase | Greenhouse | 261 | 24 | 78 | 0.84 |
| Brex | Greenhouse | 259 | 33 | 104 | 0.00 |
| Affirm | Greenhouse | 226 | 23 | 82 | 0.96 |
| Ramp | Ashby | 177 | 7 | 58 | 0.93 |
| Plaid | Ashby | 141 | 8 | 38 | 0.89 |

AI companies, all jobs: OpenAI 882, Databricks 848, Anthropic 656, Harvey 366, Scale AI 162, Perplexity 143, Cohere 113, ElevenLabs 95. That is 3,274 jobs from 9 companies in about 15 seconds.

Sample records: [`examples/sample-job.json`](examples/sample-job.json), [`examples/sample-company-summary.json`](examples/sample-company-summary.json).

## Ready-made inputs

| File | What it does |
|---|---|
| [`examples/input-fintech-hiring-summary.json`](examples/input-fintech-hiring-summary.json) | Hiring summary for 11 fintech companies |
| [`examples/input-ai-companies-jobs.json`](examples/input-ai-companies-jobs.json) | All open jobs at 9 AI companies |
| [`examples/input-european-engineering-jobs.json`](examples/input-european-engineering-jobs.json) | Engineer and developer roles at 17 European tech companies |
| [`examples/input-weekly-new-jobs-monitor.json`](examples/input-weekly-new-jobs-monitor.json) | Only new jobs since the last run, for a target account list |

The same setups are live as public tasks you can run in one click:

- [Fintech hiring tracker](https://apify.com/webdoc/company-hiring-signals/examples/fintech-hiring-tracker-stripe-ramp-brex)
- [AI companies hiring](https://apify.com/webdoc/company-hiring-signals/examples/ai-companies-hiring-open-jobs-at-openai-anthropic-perplexity)
- [Software engineer jobs at European tech companies](https://apify.com/webdoc/company-hiring-signals/examples/software-engineer-jobs-at-european-tech-companies)

## Run it from code

Python ([`examples/run_with_python.py`](examples/run_with_python.py)):

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("webdoc/company-hiring-signals").call(run_input={
    "companies": ["Stripe", "ramp.com", "https://jobs.lever.co/spotify"],
    "output": "jobs-and-summary",
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["type"], item["company"], item.get("title") or item.get("openJobs"))
```

Node.js: [`examples/run_with_node.mjs`](examples/run_with_node.mjs). Plain HTTP: [`examples/run_with_curl.sh`](examples/run_with_curl.sh).

## Use cases

- **B2B sales signals**: a company that opens five sales roles or its first data engineer is likely buying. Monitor your account list weekly and act on new roles only.
- **Recruitment agencies**: see new roles at clients and prospects as soon as they appear on the employer's own board.
- **Investors and analysts**: track headcount plans of portfolio companies and competitors by department and location.
- **Job boards and HR tech**: build a job feed straight from employer ATS data, without aggregator duplicates.

## Pricing

Pay per event on Apify: $0.003 per company whose job board is found (summary included) and $0.001 per job returned. Companies that are not found are free. Apify's free plan includes monthly credit, enough to try it on a few hundred companies.

## Notes

- The Actor reads only public job board endpoints that ATS vendors provide for publishing job ads. It does not collect personal data about candidates or employees.
- Workday, iCIMS, Taleo and SuccessFactors are not supported yet; such companies come back with `found: false` and are not charged.

## License

The examples in this repository are MIT licensed. The scraper itself runs on Apify and is maintained by WebDoc.
