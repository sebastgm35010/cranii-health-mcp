// Minimal zero-dependency Node.js 20+ client for Cranii Streamable HTTP MCP servers.
// Usage: APIFY_TOKEN="apify_api_..." node examples/node_mcp_client.mjs

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const url = 'https://cranii--global-clinical-guidelines-triangulator.apify.actor/mcp';

const res = await fetch(url, {
    method: 'POST',
    headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json',
        Accept: 'application/json, text/event-stream',
    },
    body: JSON.stringify({
        jsonrpc: '2.0',
        id: 1,
        method: 'tools/call',
        params: {
            name: 'triangulate_clinical_evidence',
            arguments: {
                query: 'hypertension',
                drugName: 'metformin',
                maxGuidelines: 2,
                maxTrials: 2,
                includeEuCtis: true,
                includeRxNorm: true,
                includeOpenFdaFaers: true,
            },
        },
    }),
});

if (!res.ok) {
    console.error(`HTTP ${res.status}:`, await res.text());
    process.exit(1);
}

const data = await res.json();
console.log(data.result?.content?.[0]?.text || JSON.stringify(data, null, 2));
