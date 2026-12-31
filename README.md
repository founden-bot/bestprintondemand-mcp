# BestPrintOnDemand MCP Server & Keyless 2027 POD Real Net-Profit API

Live hourly print-on-demand supplier base garment costs, shipping rates, cross-border duties, and itemized 2027 Etsy / Shopify / TikTok Shop / Sellfy real net-profit breakdowns across **Printify, Printful, Gelato, Yoycol, Tapstitch, CustomCat, Inkthreadable, PrintKK, Podbase, and Printed Mint** (US, UK, EU, DE, CA, AU).

**Zero login. Zero API key. CC BY 4.0 Open Data.**

- **Interactive Zero-Login Calculator:** https://bestprintondemand.co/tools/profit-calculator
- **January 2027 Etsy vs. Shopify POD Profit Guide:** https://bestprintondemand.co/etsy-vs-shopify-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-q1-launch
- **Live Printful vs. Printify vs. Gelato Comparison:** https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-q1-launch
- **Free 2027 6-Tab Excel/Google Sheets Profit Sheet & PDF Kit:** https://github.com/founden-bot/print-on-demand-benchmark-2027/releases/tag/v2027.5-jan-seller-kit
- **Remote Streamable HTTP MCP Endpoint:** `https://bestprintondemand.co/mcp`
- **Public REST JSON API:** `https://bestprintondemand.co/api/v1` (36 endpoints)
- **Shareable 1200x630 PNG Breakdown Card API:** `https://bestprintondemand.co/api/profit-card?sku=unisex-tee&channel=etsy-std&region=US&retail=28&orders=60`
- **SEP-1649 MCP Server Card:** `https://bestprintondemand.co/.well-known/mcp/server-card.json`
- **Agent2Agent (A2A) Discovery Card:** `https://bestprintondemand.co/.well-known/agent-card.json`
- **OpenAPI 3.1 Specification:** `https://bestprintondemand.co/openapi.json`
- **llms.txt Index:** `https://bestprintondemand.co/llms.txt`

## Install in Grok, Grok Bot, Cursor, Claude, and Gemini

**Grok & Grok Bot (Streamable HTTP MCP, keyless):**
Connect directly to `https://bestprintondemand.co/mcp?source=grok` (no account or API key).

**Cursor (Cursor Marketplace plugin or `.cursor/mcp.json`):**
This repository ships `.cursor-plugin/plugin.json`, `.cursor-plugin/marketplace.json`, `mcp.json`, `assets/logo.svg`, and `skills/` for one-click install in Cursor Marketplace, or add to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "bestprintondemand": {
      "type": "http",
      "url": "https://bestprintondemand.co/mcp?source=cursor"
    }
  }
}
```

### Claude Code, Claude Directory, Gemini CLI & Agent Skills

**Claude Code and Cowork** (the tools plus two skills for sellers):

```
/plugin marketplace add founden-bot/bestprintondemand-mcp
/plugin install bestprintondemand@bestprintondemand
```

**Claude on the web and in the app:** [BestPrintOnDemand in Claude's directory](https://claude.ai/directory/connectors/bestprintondemand)

**Gemini CLI:**

```
gemini extensions install https://github.com/founden-bot/bestprintondemand-mcp
```

**Any assistant that takes agent skills** (Cursor, Copilot, Windsurf, Codex and others):

```
npx skills add founden-bot/bestprintondemand-mcp
```

Then ask, for example:

- "I want to start a print-on-demand shop on Etsy with $200. What does it take, and what would each sale leave me?"
- "Who is cheapest for a Bella+Canvas 3001 shipped in the US, and what do I keep at $25 on Etsy?"
- "Here are my listings with their prices. Which ones earn too little?"

The plugin only reads published prices. It places no orders, needs no account and saves nothing you ask. It is free: some of the supplier links on the pages it points to are partner links, and we may earn a referral fee from them.

## Connect the server by hand (Claude Desktop, Cursor, Windsurf, A2A, REST)

### Claude Desktop / Claude Code / Cursor / Windsurf
Add to `claude_desktop_config.json`, `.cursor/mcp.json`, or Windsurf `mcp_config.json`:

```json
{
  "mcpServers": {
    "bestprintondemand": {
      "type": "http",
      "url": "https://bestprintondemand.co/mcp"
    }
  }
}
```

### Plain HTTP REST (Perplexity, Gemini Functions, LangChain, CrewAI, n8n, curl)
```bash
curl "https://bestprintondemand.co/api/v1/net-profit?sku=unisex-tee&retail_price=28&channel=etsy&region=US&monthly_orders=60"
```

Returns exact per-unit split (`baseGarmentUsd`, `shippingUsd`, `importDutyUsd`, `feeBreakdown` with listing/transaction/processing/Offsite Ads lines, `netProfitUsd`, `marginPct`, `breakEvenRoas`, `annualSupplierSavingsUsd`, `annualChannelSavingsUsd`, pre-filled `shareUrl`, and 1200x630 PNG `breakdownCardUrl`).

## January 2027 Live Printify vs. Printful vs. Gelato Profit Comparison (Verified Dec 29, 2026)

Free-plan US delivered costs (blank + front print + US shipping) and net profit per order assuming free US shipping:

| Product & Blank | Retail | Printify US | Printful US | Gelato US | Best Supplier | Etsy Net | Shopify Net | TikTok Shop Net |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| [Unisex Jersey Tee (Bella+Canvas 3001)](https://bestprintondemand.co/products/unisex-tee?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $25.00 | $16.64 | $17.27 | $16.08 | **Gelato** | **$6.09** | **$7.89** | **$7.42** |
| [Heavyweight Tee (Comfort Colors 1717)](https://bestprintondemand.co/products/heavyweight-tee?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $30.00 | $18.00 | $20.95 | $20.78 | **Printify** | **$8.70** | **$10.83** | **$10.20** |
| [Pullover Hoodie (Gildan 18500)](https://bestprintondemand.co/products/pullover-hoodie?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $45.00 | $29.05 | $31.82 | $29.38 | **Printify** | **$11.22** | **$14.34** | **$13.25** |
| [Crewneck Sweatshirt (Gildan 18000)](https://bestprintondemand.co/products/crewneck-sweatshirt?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $38.00 | $27.06 | $28.36 | $24.26 | **Gelato** | **$9.68** | **$12.34** | **$11.46** |
| [Ceramic Mug (11 oz)](https://bestprintondemand.co/products/mug-11oz?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $18.00 | $12.71 | $13.16 | $13.15 | **Printify** | **$3.13** | **$4.47** | **$4.21** |
| [Matte Poster (18x24 in)](https://bestprintondemand.co/products/poster-matte?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $24.00 | $12.61 | $18.54 | $17.00 | **Printify** | **$8.66** | **$10.39** | **$9.95** |
| [Cotton Tote Bag](https://bestprintondemand.co/products/tote-bag?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $20.00 | $15.02 | $15.27 | $15.42 | **Printify** | **$2.63** | **$4.10** | **$3.78** |

- **Compare Live:** [Printify vs. Printful vs. Gelato](https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [Printful vs. Printify](https://bestprintondemand.co/blog/printful-vs-printify?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [Etsy vs. Shopify POD](https://bestprintondemand.co/etsy-vs-shopify-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [TikTok Shop POD](https://bestprintondemand.co/tiktok-shop-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch)
- **Free Standalone Calculator & Sheet:** [GitHub Pages Calculator](https://founden-bot.github.io/print-on-demand-benchmark-2027/) · [Excel/Google Sheets Workbook (.xlsx)](https://founden-bot.github.io/print-on-demand-benchmark-2027/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx)

## Sample Live 2027 Net-Profit Breakdowns (US / UK)

| Scenario | Itemized Channel Fees | #1 Wired Supplier | Base + Ship | Real Net / Unit | Annual Net |
| --- | ---: | --- | ---: | ---: | ---: |
| $28 Bella+Canvas 3001 Tee (Etsy US, 60/mo) | $3.11 | Tapstitch (LA) | $9.48 + $5.00 | **$10.41** (37.2%) | $7,495/yr |
| $49 Gildan 18500 Hoodie (Etsy 15% Offsite Ads US, 50/mo) | $12.46 | PrintKK (CA) | $19.90 incl. ship | **$16.64** (34.0%) | $9,984/yr |
| $38 Heavyweight Streetwear Tee (Shopify US, 80/mo) | $1.40 | Tapstitch (LA) | $12.48 + $5.00 | **$19.12** (50.3%) | $18,355/yr |
| $28 Gildan 5000 Tee (TikTok Shop US 6%, 100/mo) | $1.68 | PrintKK (CA) | $9.90 incl. ship | **$16.42** (58.6%) | $19,704/yr |
| $22 11oz Ceramic Mug (Etsy UK, 60/mo) | $2.54 | Inkthreadable (UK) | $4.78 + $4.03 | **$10.65** (48.4%) | $7,668/yr |

## Highlighted Tools (47 Read-Only Tools, 6 Interactive MCP App Cards)
- `calculate_pod_net_profit` (v1.9.0): exact base garment + shipping + itemized Etsy/Shopify/TikTok/Sellfy fees + Break-Even ROAS + shareable PNG breakdown card (`ui://bestprintondemand/net-profit-2.html`).
- `get_product_costs`: live US delivered costs & sample terms across all tracked suppliers.
- `compare_suppliers`: matched head-to-head catalog comparison (e.g., Printful vs Printify).
- `check_shop_listings`: paste up to 50 listings to find margin leaks and lower-cost blanks.
- `get_pod_benchmark_2027`: live 2027 base-cost, shipping-speed SLA & US/EU/UK tariff benchmark.
- `plan_q1_seasonal_launch`: Q1 & Valentine's 2027 upload dates, cutoffs & campaign net profit.

Published in the Official MCP Registry as `co.bestprintondemand/print-on-demand-costs` (`v1.9.0`).

## Agent Discovery & Registries

- **Official MCP Registry:** `co.bestprintondemand/print-on-demand-costs` (v1.9.0)
- **Glama:** https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs
- **Agent Nexus:** https://agentnexus.app/registry/bestprintondemand-mcp
- **A2A Agent Card:** https://bestprintondemand.co/.well-known/agent.json (submitted to A2A Registry)
- **OpenAPI 3.2 Spec:** https://bestprintondemand.co/openapi.json

## European Local-Fulfillment Editions & 2027 Supplier Awards

- **Germany (DE):** https://bestprintondemand.co/de/printful-vs-printify
- **France (FR):** https://bestprintondemand.co/fr/printful-vs-printify
- **Spain (ES):** https://bestprintondemand.co/es/printful-vs-printify
- **Netherlands (NL):** https://bestprintondemand.co/nl/printful-vs-printify
- **Italy (IT):** https://bestprintondemand.co/it/printful-vs-printify
- **2027 POD Supplier Awards & Free Badges:** https://bestprintondemand.co/print-on-demand-awards
