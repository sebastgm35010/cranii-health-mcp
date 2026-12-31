# Build-Once Distribution Submission Kit (`cranii.app`)

One-time submissions that keep generating organic discovery passively.

## 1. Official MCP Registry (`registry.modelcontextprotocol.io`)

Namespace prepared: **`app.cranii/*`** (4 validated manifests in `../registry/*.server.json`).

```bash
# Install official publisher CLI (if not installed)
# Or download binary from https://github.com/modelcontextprotocol/registry/releases
mcp-publisher login dns --domain cranii.app --private-key <HEX_ED25519_PRIVATE_KEY>
for f in registry/*.server.json; do
  mcp-publisher validate "$f"
  mcp-publisher publish "$f"
done
```

Alternatively, authenticate with GitHub (`io.github.sebastgm35010/*`):
```bash
mcp-publisher login github
```
Once published, **Glama**, **PulseMCP**, and **Smithery** ingest from the Official Registry automatically.

## 2. Awesome MCP Servers (`https://mcpservers.org/submit`)

Submit once per server (or main hub + radar):
- **Checkbox:** Check **"This server supports remote connections"**
- **Repository:** `https://github.com/sebastgm35010/cranii-health-mcp`
- **Category:** Healthcare / Research / Data
- **Description (Clinical):** `Triangulate peer-reviewed guidelines (Europe PMC + PubMed), US/EU clinical trials (CT.gov v2 + EU CTIS), NIH RxNorm concepts, and openFDA labels, recalls & FAERS signals over Streamable HTTP MCP.`
- **Description (Safety Radar):** `Monitor medicine shortages, drug recalls, device recalls & safety updates across 5 authorities (US FDA, EU EMA, UK MHRA, Health Canada RSS, Spain AEMPS) over Streamable HTTP MCP.`
- **Official Registry Name:** `app.cranii/clinical-guidelines` / `app.cranii/pharma-safety-radar`

## 3. Glama (`https://glama.ai/mcp/servers`)

Click **Add Server** and paste `https://github.com/sebastgm35010/cranii-health-mcp`.

## 4. n8n Creator Hub (`https://creators.n8n.io`)

Upload the 3 sanitized templates from `../n8n-templates/`:
1. `01-pharma-shortages-5-agency-telegram.json` — *"Daily 5-Agency Pharma Shortages & Safety Alerts (FDA, EMA, MHRA, Health Canada, AEMPS) to Telegram"*
2. `02-clinical-evidence-faers-brief.json` — *"Clinical Guidelines, EU CTIS Trials, RxNorm & openFDA FAERS Research Brief"*
3. `03-iberoamerica-pharma-cmed-pricing-monitor.json` — *"Ibero-America Drug Registry & Brazil CMED Pricing Monitor (CO / BR / ES / PE)"*

## 5. Google Search Console (`https://search.google.com/search-console`)

1. Add Domain property: `cranii.app` (verify via Cloudflare DNS TXT record).
2. Submit sitemap: `https://cranii.app/sitemap.xml`.
3. Request indexing for `/` and `/actors/clinical-guidelines-mcp/`, `/actors/pharma-safety-shortages-radar/`, `/actors/latam-pharma-regulatory-api/`, `/actors/peru-health-registry-diff/`.
