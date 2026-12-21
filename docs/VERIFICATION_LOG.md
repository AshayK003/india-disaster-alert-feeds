# Verification log — 2026-12-21 (initial)

All probes from the research network in India; several hosts intermittently
reset TLS connections, so statuses are best-observed across retries and
weekly CI provides a second network's opinion.

| Source | Probe | Result |
|---|---|---|
| NDMA SACHET JSON | GET FetchAllAlertDetails | ✅ 200, JSON array, **16 active alerts** (fog/avalanche etc. with validity windows + issuing agencies) |
| SACHET demo script | `scripts/fetch_sachet.py` | ✅ prints live table |
| RSMC New Delhi | GET portal + link inventory | ✅ 200; bulletin PDFs under download.php?path=uploads/… |
| CWC flood pages | GET /en/flood, /en/flood-forecasting-hydrological-observation | ✅ 200; FloodWatch India app + 7-day advisory named on-page |
| INCOIS forecast | GET /site/forecast.jsp | ✅ 200 (old /portal/osf/osf.jsp = 404, updated in registry) |
| INCOIS TEWS | GET tsunami.incois.gov.in/TEWS | ⚠️ certificate-chain verification failed from this network |
| NCS Seismology | GET seismo.gov.in (default TLS) | ❌ UNSAFE_LEGACY_RENEGOTIATION_DISABLED |
| NCS Seismology | GET with OP_LEGACY_SERVER_CONNECT | ✅ 200; riseq event pages linked |
| USGS quake feed | GET 4.5_week.geojson | ✅ 200, 109 features |
| IMD Mausam | GET mausam.imd.gov.in | ⚠️ connection resets (both attempts) |
| IMD Agromet | GET agrometeorology.imd.gov.in | ⚠️ DNS resolution failed (both attempts) |

Endpoint discovery credit: SACHET JSON URL/fields cross-checked against an
independent open-source consumer (masudur0411/Expressive-Aether,
SachetAlertRepository.kt) before live-testing it ourselves.
