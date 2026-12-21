#!/usr/bin/env python3
"""Weekly probe of every alert source in data/feeds.json (stdlib only).

SACHET gets a real JSON parse check (array expected). Everything else is a
landing-page GET — these portals serve PDFs/maps, so 200 means "source up",
not "new bulletin parsed". Exit 1 only on genuine 404/410/5xx.
Resets/timeouts are reported (IMD/CWC/INCOIS servers are intermittently
reachable from many networks) and are not fatal.
"""
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "feeds.json"
UA = {"User-Agent": "india-disaster-alert-feeds-checker/1.0"}

# seismo.gov.in requires legacy TLS renegotiation with modern clients.
SSL_CTX = ssl.create_default_context()
SSL_CTX.options |= getattr(ssl, "OP_LEGACY_SERVER_CONNECT", 0x4)


def probe(entry: dict) -> str:
    url = entry.get("probe_url") or entry.get("source_url")
    if not url:
        return "docs-only"
    try:
        req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"} if entry.get("expect_json") else UA)
        with urllib.request.urlopen(req, timeout=35, context=SSL_CTX) as resp:
            # JSON feeds can exceed 64KB (USGS week feed); read fully (capped 8MB).
            body = resp.read(8_000_000)
            if entry.get("expect_json"):
                parsed = json.loads(body.decode("utf-8", "ignore"))
                if isinstance(parsed, list):
                    return f"json-ok-{len(parsed)}"
                if isinstance(parsed, dict) and isinstance(parsed.get("features"), list):
                    return f"json-ok-{len(parsed['features'])}"  # GeoJSON (USGS)
                return "json-not-array"
            return f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        return f"http-{exc.code}"
    except json.JSONDecodeError:
        return "json-parse-fail"
    except Exception:  # noqa: BLE001 - resets are network-shaped; report, don't fail
        return "reset-here"


def main() -> int:
    update = "--update" in sys.argv
    data = json.loads(DATA.read_text(encoding="utf-8"))
    today = date.today().isoformat()
    bad = []
    for e in data["feeds"]:
        status = probe(e)
        print(f"{status:<18} {e['name']}")
        if status in ("http-404", "http-410", "json-parse-fail") or (status.startswith("http-5") and len(status) == 6):
            bad.append(f"{e['name']}: {status}")
        if update:
            e["status"] = status
            e["last_checked"] = today
        time.sleep(1.5)
    if update:
        data["verified_on"] = today
        DATA.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"\nUpdated {DATA}")
    if bad:
        print("\nProblems:")
        for b in bad:
            print(" -", b)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
