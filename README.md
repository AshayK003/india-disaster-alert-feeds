# India Disaster Alert Feeds — IMD, NDMA SACHET, CWC Floods, INCOIS & Earthquake Sources, Verified

> **Which Indian disaster-alert sources can a program actually consume — and which are PDFs in a trench coat?**
> An honest catalogue: NDMA SACHET's live JSON API (tested), IMD warnings, RSMC cyclone bulletins, CWC flood forecasts, INCOIS ocean/tsunami products, seismology feeds — format, cadence, access, and weekly probe status for each.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![SACHET verified](https://img.shields.io/badge/SACHET%20JSON%20API-live--verified-brightgreen.svg)](#verification-status)
[![Weekly check](https://img.shields.io/badge/weekly%20probe-GitHub%20Actions-2088FF.svg)](.github/workflows/weekly-check.yml)
[![Sources](https://img.shields.io/badge/sources-9-blue.svg)](#contents)

**Keywords:** India disaster alerts API · NDMA SACHET JSON · IMD weather warnings · CWC flood forecast · FloodWatch India · INCOIS ocean state forecast · tsunami bulletin India · earthquake feed India seismology.

> ⚠️ **Life-safety note:** this is a developer catalogue, not an alerting service. For emergencies use official channels (1930/112, state SDMA/DM control rooms, IMD/CWC/INCOIS directly). When seconds matter, the authoritative source is the issuing agency's own dissemination (including cell-broadcast/SACHET-to-handset), not a third-party parser of it.

---

## Contents

- [Quick chooser](#quick-chooser--i-need-hazard-x-use-y)
- [The one real API: NDMA SACHET](#the-one-real-json-api--ndma-sachet)
- [Source catalogue](#source-catalogue)
- [Verification status](#verification-status)
- [Caveats](#caveats)
- [Related](#related)
- [Contributing](#contributing)

---

## Quick chooser — I need hazard X, use Y

| Hazard / need | Primary source | Machine-readable? |
|---|---|---|
| **Anything, location-filtered** | **NDMA SACHET JSON** | ✅ JSON array, live-verified |
| Severe weather warnings (rain/thunderstorm/heat/fog) | IMD Mausam portal (+ via SACHET) | portal/PDF |
| Tropical cyclones | RSMC New Delhi bulletins (+ via SACHET) | PDF bulletins |
| River floods: levels & forecasts | CWC FloodWatch/portal | portal/app |
| Waves, wind, surge (fishing/marine) | INCOIS Ocean State Forecast | portal maps/bulletins |
| Tsunami | INCOIS TEWS (+ via SACHET) | bulletins |
| Earthquakes (India) | NCS Seismology (official) · USGS feed (programmatic) | portal · ✅ JSON |
| Farm advisories by district | IMD Agromet/AICRPAM | portal pages |

## The one real JSON API — NDMA SACHET

India's national alert dissemination system (`sachet.ndma.gov.in`, CAP ecosystem) exposes its public website's alert array:

```
GET https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertDetails
```

Verified live 2026-12-21: **16 active alerts** (dense fog in Punjab/Haryana, avalanche warnings in J&K…), each with `identifier`, `severity`/`severity_color` (red/orange/yellow), `disaster_type`, `area_description`, `warning_message`, `alert_source` (IMD or a state SDMA), validity window, `centroid`, and `area_covered` km² — everything needed for location-filtered alerting.

```bash
python scripts/fetch_sachet.py            # stdlib demo: prints active alerts
```

Be a good citizen: cache ≥15 minutes (the reference Android consumer does), identify your client, and treat the endpoint as a public website backend — stable in practice, unversioned in contract. Weekly JSON-parse probes in CI watch for shape changes.

## Source catalogue

_Machine-readable: [`data/feeds.json`](data/feeds.json). Status key in verification section._

| Source | Org | Format | Cadence | Access |
|---|---|---|---|---|
| **NDMA SACHET** | NDMA | ✅ JSON API | active alerts, issued by IMD/SDMAs | open GET |
| IMD Mausam warnings | IMD | portal/maps/PDF | warning cycles + nowcasts | open (flaky) |
| RSMC New Delhi | IMD (WMO RSMC) | PDF bulletins | event-driven | open |
| CWC Flood Forecasting / FloodWatch | Central Water Commission | portal + app | daily in flood season | open |
| INCOIS Ocean State Forecast | INCOIS | portal maps/bulletins | daily + advisories | open |
| INCOIS TEWS | INCOIS | bulletins | event-driven | open |
| NCS Seismology | IMD/NCS | portal + event pages | event-driven | open (legacy TLS) |
| USGS Earthquake Catalog | USGS | ✅ GeoJSON | near-real-time | open, no key |
| IMD Agromet advisories | IMD/AICRPAM | portal pages | twice-weekly (season) | open |

## Verification status

| Date | Check | Result |
|---|---|---|
| 2026-12-21 | SACHET `FetchAllAlertDetails` | ✅ HTTP 200 JSON, 16 active alerts, fields as documented |
| 2026-12-21 | `scripts/fetch_sachet.py` end-to-end | ✅ prints live alert table |
| 2026-12-21 | RSMC New Delhi, CWC flood pages, INCOIS forecast page, Seismo (legacy-TLS workaround) | ✅ HTTP 200 portals |
| 2026-12-21 | USGS 4.5_week GeoJSON | ✅ HTTP 200, 109 features |
| 2026-12-21 | Mausam portal, Agromet host | ⚠️ connection resets / DNS failures from research network (retry on yours) |
| 2026-12-21 | INCOIS TEWS subdomain | ⚠️ TLS cert-chain verification failed from research network |

Full log: [docs/VERIFICATION_LOG.md](docs/VERIFICATION_LOG.md) · Method & status meanings: [docs/METHODOLOGY.md](docs/METHODOLOGY.md).

## Caveats

- **Most official alerting is dissemination-first, API-second.** IMD/CWC/INCOIS publish for humans (portals, PDFs, apps, cell broadcast); programmatic access beyond SACHET/USGS means scraping portals that redesign without notice. Entries say so plainly instead of implying an API exists.
- **SACHET is the aggregation layer** — IMD and SDMA warnings flow into it, which is why it's the practical programmatic entry point despite being a website backend.
- **Old URLs die:** INCOIS's old `/portal/osf/osf.jsp` now 404s (use `/site/forecast.jsp`). Weekly probes exist to catch exactly this.
- **TLS quirks are real:** seismo.gov.in needs legacy renegotiation enabled in some clients; TEWS had cert-chain issues from our network. Documented per-source so builders aren't surprised at 2 a.m.
- **Latency honesty:** bulletins are issued on agency cycles; "real-time" usually means "minutes-to-hours after analysis", except USGS quake feeds and SACHET's dissemination layer.

## Related

- **[imd-historical-weather-data-india](https://github.com/AshayK003/imd-historical-weather-data-india)** — historical gridded rainfall/temperature (the past; this repo is the present tense).
- **[awesome-india-free-apis](https://github.com/AshayK003/awesome-india-free-apis)** — no-key weather/geocoding APIs for building on top of alerts.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md): new sources need cadence + format honesty (PDF is PDF) and a dated probe. Broken endpoint? Issue with source, date, error type.

---

_Developer catalogue of official Indian alert sources; weekly probed. In an emergency, trust agency dissemination (112 / SDMA / IMD / CWC / INCOIS) over any parser._
