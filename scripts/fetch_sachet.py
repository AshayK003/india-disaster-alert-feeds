#!/usr/bin/env python3
"""Fetch live NDMA SACHET alerts (JSON) and print a compact table.

Endpoint (public website backend, documented by community consumers):
  https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertDetails
Returns a JSON array of currently active alerts with fields incl.
identifier, severity, severity_color, disaster_type, area_description,
warning_message, alert_source, effective_start/end_time, centroid, area_covered.

Cache responsibly (the reference Android consumer caches 15 minutes);
polling faster helps nobody. Stdlib only.

Usage: python scripts/fetch_sachet.py [--limit N]
"""
import argparse
import json
import sys
import urllib.request

URL = "https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertDetails"
UA = {"User-Agent": "india-disaster-alert-feeds/1.0 (+https://github.com/AshayK003/india-disaster-alert-feeds)",
      "Accept": "application/json"}


def fetch_alerts(timeout: int = 40) -> list:
    req = urllib.request.Request(URL, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed official URL)
        return json.loads(resp.read().decode("utf-8", "ignore"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="List active NDMA SACHET alerts for India")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args(argv)
    alerts = fetch_alerts()
    print(f"{len(alerts)} active SACHET alert(s):\n")
    for a in alerts[: args.limit]:
        print(f"- [{a.get('severity_color') or a.get('severity')}] {a.get('disaster_type')} — {a.get('area_description')}")
        window = a.get("effective_start_time") or ""
        end = a.get("effective_end_time") or ""
        if window or end:
            print(f"    valid: {window} -> {end}  (source: {a.get('alert_source')})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
