"""Run the Company Hiring Signals Actor and print a hiring summary.

pip install apify-client
export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
python run_with_python.py
"""
import json
import os
from pathlib import Path

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = json.loads(Path(__file__).with_name("input-fintech-hiring-summary.json").read_text())

run = client.actor("webdoc/company-hiring-signals").call(run_input=run_input)

rows = [i for i in client.dataset(run["defaultDatasetId"]).iterate_items() if i["type"] == "company"]
for r in sorted(rows, key=lambda r: r.get("openJobs") or 0, reverse=True):
    print(f'{r["company"]:<25} {r.get("ats") or "-":<16} open={r.get("openJobs")} last30d={r.get("postedLast30Days")}')
