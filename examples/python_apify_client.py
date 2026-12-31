#!/usr/bin/env python3
"""Zero-dependency Python client for Cranii Apify Actors (sync REST endpoint).

Usage:
    APIFY_TOKEN="apify_api_..." python examples/python_apify_client.py
"""
import json
import os
import sys
import urllib.request

TOKEN = os.environ.get("APIFY_TOKEN")
if not TOKEN:
    sys.exit("Set APIFY_TOKEN environment variable first.")

ACTOR = "cranii~global-pharma-safety-shortages-radar"
URL = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items?token={TOKEN}"

payload = {
    "searchTerm": "insulin",
    "feeds": [
        "US_FDA_SHORTAGES",
        "EU_EMA_SHORTAGES",
        "CA_HEALTH_CANADA_RECALLS",
        "ES_AEMPS_SHORTAGES",
    ],
    "maxResultsPerFeed": 3,
}

req = urllib.request.Request(
    URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=90) as resp:
    items = json.loads(resp.read().decode("utf-8"))

print(f"Received {len(items)} normalized alert(s):")
for item in items:
    print(f"- [{item.get('agency')}] {item.get('title') or item.get('product')} ({item.get('severityOrStatus')})")
