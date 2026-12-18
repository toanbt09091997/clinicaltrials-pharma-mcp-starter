# ClinicalTrials.gov v2 — Zero-Key Pharma Leads CLI + MCP Starter

Extract live recruiting clinical trials, pharma/biotech lead sponsors, enrollment counts, and **central trial coordinator emails & phone numbers** using **Python stdlib only** (zero paid API keys).

## Quick Start (Python CLI — Zero Dependencies)
```bash
python clinicaltrials_cli.py --condition oncology --status RECRUITING --limit 5
python clinicaltrials_cli.py --condition diabetes --sponsor Pfizer --limit 10
```

## Connect Directly to Claude Desktop / Cursor (Managed MCP Server)
Need pagination up to 500 trials, structured Apify datasets, scheduled runs, or MCP integration? Use our managed Apify Store Actor:
- **Managed Apify Store Actor:** https://apify.com/toanbd_dev/clinicaltrials-gov-studies-monitor

```json
{
  "mcpServers": {
    "clinicaltrials-monitor": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "toanbd_dev/clinicaltrials-gov-studies-monitor"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Ready-to-Import n8n Automation & Browser Kits
- **[10 Zero-API-Key n8n Workflows Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — ClinicalTrials.gov + US FDA Recalls & 510(k) + SEC EDGAR + EU TED Tenders + Federal Register + OSV.dev CVEs.
- **[B2B AI Agent & n8n Intelligence Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 managed MCP + n8n workflows.
- **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click browser tech stack, email & CSV lead extractor.

## License
MIT
