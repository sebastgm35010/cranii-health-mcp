# Cranii Health & Pharma Regulatory MCP Servers

Clean, zero-PII HTTP/JSON APIs and native **Streamable HTTP MCP (`/mcp`)** servers hosted on Apify Cloud — built for clinicians, healthtech engineers, n8n workflows, and AI agents.

**Documentation & Live Previews:** [cranii.app](https://cranii.app) · **Peru Preview:** [salud.cranii.app](https://salud.cranii.app) · **Apify Store:** [apify.com/cranii](https://apify.com/cranii)

## Live APIs & MCP Endpoints

| API | Coverage | Direct MCP Endpoint (`/mcp`) | MCP Tool | PPE Pricing |
| :--- | :--- | :--- | :--- | :--- |
| **[Clinical Guidelines, Trials, RxNorm & FDA Safety](https://cranii.app/actors/clinical-guidelines-mcp/)** | 8 sources: Europe PMC, PubMed, CT.gov v2, EU CTIS, NIH RxNorm, openFDA Label/Recalls/FAERS | `https://cranii--global-clinical-guidelines-triangulator.apify.actor/mcp` | `triangulate_clinical_evidence` | `$0.005`/query + `$0.001`/record |
| **[5-Agency Drug Shortages & Safety Radar](https://cranii.app/actors/pharma-safety-shortages-radar/)** | 8 feeds / 5 authorities: US FDA, EU EMA, UK MHRA, Health Canada (live RSS), Spain AEMPS | `https://cranii--global-pharma-safety-shortages-radar.apify.actor/mcp` | `query_pharma_safety_alerts` | `$0.0015`/alert |
| **[Ibero-America Pharma Regulatory & Pricing API](https://cranii.app/actors/latam-pharma-regulatory-api/)** | 7 feeds: CO INVIMA (active/renewal/expired), BR ANVISA + CMED prices (`PF 0%`/`PMC 0%`), ES AEMPS CIMA, PE | `https://cranii--latam-pharma-regulatory-unified.apify.actor/mcp` | `search_latam_pharma_registry` | `$0.0015`/record |
| **[Peru Open-Health Full Registry & Diff API](https://cranii.app/actors/peru-health-registry-diff/)** | 36,388 RENIPRESS IPRESS, 1,727 monthly diffs, 4,237 TEDEF EAN-13 (`k >= 10`), 979 CIE-10, 34,130 CENARES | `https://cranii--peru-health-registry-diff.apify.actor/mcp` | `query_peru_health_registry` | `$0.001`/record |

*Zero ghost billing: empty queries (`0` matched records) incur `$0.00`.*

## Quickstart

### Claude Desktop / Cursor
Copy [`configs/claude-desktop.json`](./configs/claude-desktop.json) or [`configs/cursor-mcp.json`](./configs/cursor-mcp.json) and replace `<YOUR_APIFY_TOKEN>` with your Apify token.

### Node.js
```bash
export APIFY_TOKEN="apify_api_..."
node examples/node_mcp_client.mjs
```

### Python
```bash
export APIFY_TOKEN="apify_api_..."
python examples/python_apify_client.py
```

### n8n Workflow Templates
Import any sanitized JSON from [`n8n-templates/`](./n8n-templates/):
1. `01-pharma-shortages-5-agency-telegram.json` — Scheduled 5-agency shortage & recall radar -> Telegram alert.
2. `02-clinical-evidence-faers-brief.json` — Form trigger -> Clinical guidelines + EU CTIS + RxNorm + FAERS brief.
3. `03-iberoamerica-pharma-cmed-pricing-monitor.json` — Compare molecule status and BR CMED ceiling prices across CO/BR/ES/PE.

## Compliance & Disclaimer

- **Zero PII** (`Ley N.° 29733`, strict `k >= 10` anonymity on TEDEF aggregates).
- **Zero `WHOCC ATC/DDD` redistribution** (stripped at parse time).
- **Attribution:** ODC-By 1.0 (`datosabiertos.gob.pe` — PCM / SUSALUD / CENARES) and official public APIs (FDA, EMA, MHRA, Health Canada, AEMPS, INVIMA, ANVISA, Europe PMC, NCBI, NIH).
- **Disclaimer:** Informational and technical research reference only — not medical advice.

This repository contains **client configs, examples, n8n templates, and MCP registry manifests only** — no private datasets or credentials.
