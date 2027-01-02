# BestPrintOnDemand MCP Server & Keyless 2027 POD Real Net-Profit API

Live hourly print-on-demand supplier base garment costs, shipping rates, cross-border duties, and itemized 2027 Etsy / Shopify / TikTok Shop / Sellfy real net-profit breakdowns across **Printify, Printful, Gelato, Yoycol, Tapstitch, CustomCat, Inkthreadable, PrintKK, Podbase, and Printed Mint** (US, UK, EU, DE, CA, AU).

**Zero login. Zero API key. CC BY 4.0 Open Data.**


## January 2027 Update: Live US, UK & EU Fulfillment Margins, Shipping Speeds & Group Orders

Updated **January 2, 2027**: the remote MCP server (`https://bestprintondemand.co/mcp`) and keyless REST API (`/api/v1`) now cover live **US (USD), UK (GBP), and EU (EUR)** Q1 2027 fulfillment margins, monthly order volumes, business-day delivery speeds, Q1 seasonal cutoffs (Valentine's Day through Mother's Day), screen printing vs POD break-even (Vivid Customs live Gildan 5000 tiers from $8.50 at 12 shirts), and mixed-size club merch runs:

- `compare_q1_pod_margins_and_fulfillment` (`GET /api/v1/q1-margin-fulfillment?region=UK&product=unisex-tee&monthly_orders=50`): live US/UK/EU base + shipping + import charges, Etsy/Shopify/TikTok Shop net profit per unit and per month, and stated business-day fulfillment speed.
- `get_pod_benchmark_2027` (`GET /api/v1/benchmark-2027?section=summary`): 99 product types, 61 exact blanks, US shipping SLAs, 2027 US/UK/EU regional margins, and 2027 tariff rules.
- `get_price_for_custom_team_or_event_shirts` (`GET /api/v1/group-order?product=t-shirts&quantity=30`): bulk POD vs screen printing break-even and club merch run splits.
- Interactive calculators: [Q1 US/UK/EU Calculator](https://bestprintondemand.co/q1-print-on-demand-calculator?utm_source=github&utm_medium=mcp-readme&utm_campaign=q1-2027-offgoogle-dist) · [Screen Printing vs POD](https://bestprintondemand.co/screen-printing-vs-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=q1-2027-offgoogle-dist) · [Club Merch Run Planner](https://bestprintondemand.co/club-merch-run?utm_source=github&utm_medium=mcp-readme&utm_campaign=q1-2027-offgoogle-dist) · [2027 Benchmark Dataset](https://bestprintondemand.co/print-on-demand-benchmark-2027?utm_source=github&utm_medium=mcp-readme&utm_campaign=q1-2027-offgoogle-dist)

- **Interactive Zero-Login Calculator:** https://bestprintondemand.co/tools/profit-calculator
- **January 2027 Etsy vs. Shopify POD Profit Guide:** https://bestprintondemand.co/etsy-vs-shopify-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-q1-launch
- **Live Printful vs. Printify vs. Gelato Comparison:** https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-q1-launch
- **Free 2027 6-Tab Excel/Google Sheets Profit Sheet & PDF Kit:** https://github.com/founden-bot/print-on-demand-benchmark-2027/releases/tag/v2027.5-jan-seller-kit
- **Remote Streamable HTTP MCP Endpoint:** `https://bestprintondemand.co/mcp`
- **Public REST JSON API:** `https://bestprintondemand.co/api/v1`
- **Shareable 1200x630 PNG Breakdown Card API:** `https://bestprintondemand.co/api/profit-card?sku=unisex-tee&channel=etsy-std&region=US&retail=28&orders=60`
- **SEP-1649 MCP Server Card:** `https://bestprintondemand.co/.well-known/mcp/server-card.json`
- **Agent2Agent (A2A) Discovery Card:** `https://bestprintondemand.co/.well-known/agent-card.json`
- **OpenAPI specification:** `https://bestprintondemand.co/openapi.json`
- **llms.txt Index:** `https://bestprintondemand.co/llms.txt`

## Will a $25 shirt cover every size?

Ask your connected assistant to do this before you publish an Etsy listing.

> Compare a Bella+Canvas 3001 in L and 4XL at $25 with free US shipping on Etsy. Use a single front print, the same shirt and the same print method. Show the cost, Etsy fees and money left for each size. Then price one black L sample before I open a shop. Which discounts expire, and can I choose the printer?

In the December 31, 2026 check, the lowest delivered price among Printify, Printful and Gelato changed from $16.08 at Gelato in L to $23.27 at Printful in 4XL. With standard US Etsy fees of $2.83, that left **$6.09 in L and a $1.10 loss in 4XL** before ads, refunds and taxes. The sample price is a separate expense.

[Check a sample](https://bestprintondemand.co/print-on-demand-samples?blank=bella-canvas-3001&size=L&color=Black&utm_source=github&utm_medium=mcp-readme&utm_campaign=jan27-first-print&utm_content=sample#sample-planner) · [Check the 4XL price](https://bestprintondemand.co/products/unisex-tee?sell=25&channel=etsy&garment_size=4XL&quote_supplier=printful&utm_source=github&utm_medium=mcp-readme&utm_campaign=jan27-first-print&utm_content=size#offers) · [Try your own price](https://bestprintondemand.co/tools/profit-calculator?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan27-first-print&utm_content=margin)

[Run the same check in Python](examples/first_listing.py) with the standard library from the repository root. It uses `get_product_costs` for customer orders and `plan_pod_sample_order` for the one-time test. The sample check is always black L and shows the regular price beside it. Size estimates use the standard front print and can vary by color.

```sh
python3 examples/first_listing.py
python3 examples/first_listing.py --style 18500 --price 45 --shop shopify-own --sizes L 3XL
python3 examples/first_listing.py --style 1717 --price 35 --shop tiktok-shop --sizes XL 4XL
```

Choose 3001, 1717, 18500 or 18000. [Compare the three suppliers](https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan27-first-print&utm_content=suppliers) or download the [sample cost data](https://github.com/founden-bot/print-on-demand-benchmark-2027/releases/tag/v2027.6-sample-orders) and [size data](https://github.com/founden-bot/print-on-demand-benchmark-2027/releases/tag/v2027.7-cost-by-size).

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

The free connector reads published prices. It places no orders and requires no BestPrintOnDemand account.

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

## Printify, Printful and Gelato prices checked December 29, 2026

One item printed and shipped in the US on each supplier’s free plan. The buyer pays no shipping. Each shop column uses the cheapest of these three suppliers and subtracts standard US selling fees before ads, tax, creator commissions and monthly plan costs.

| Product & Blank | Retail | Printify US | Printful US | Gelato US | Best Supplier | Etsy Net | Shopify Net | TikTok Shop Net |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| [Unisex Jersey Tee (Bella+Canvas 3001)](https://bestprintondemand.co/products/unisex-tee?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $25.00 | $16.64 | $17.27 | $16.08 | **Gelato** | **$6.09** | **$7.89** | **$7.42** |
| [Heavyweight Tee (Comfort Colors 1717)](https://bestprintondemand.co/products/heavyweight-tee?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $30.00 | $18.00 | $20.95 | $20.78 | **Printify** | **$8.70** | **$10.83** | **$10.20** |
| [Pullover Hoodie (Gildan 18500)](https://bestprintondemand.co/products/pullover-hoodie?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $45.00 | $29.05 | $31.82 | $29.38 | **Printify** | **$11.22** | **$14.34** | **$13.25** |
| [Crewneck Sweatshirt (Gildan 18000)](https://bestprintondemand.co/products/crewneck-sweatshirt?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $38.00 | $27.06 | $28.36 | $24.26 | **Gelato** | **$9.68** | **$12.34** | **$11.46** |
| [Ceramic Mug (11 oz)](https://bestprintondemand.co/products/mug-11oz?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $18.00 | $12.71 | $13.16 | $13.15 | **Printify** | **$3.13** | **$4.47** | **$4.21** |
| [Matte Poster (18x24 in)](https://bestprintondemand.co/products/poster-matte?size_in=18x24&utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $24.00 | $12.61 | $18.54 | $17.00 | **Printify** | **$8.66** | **$10.39** | **$9.95** |
| [Cotton Tote Bag](https://bestprintondemand.co/products/tote-bag?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) | $20.00 | $15.02 | $15.27 | $15.42 | **Printify** | **$2.63** | **$4.10** | **$3.78** |

- **Compare Live:** [Printify vs. Printful vs. Gelato](https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [Printful vs. Printify](https://bestprintondemand.co/blog/printful-vs-printify?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [Etsy vs. Shopify POD](https://bestprintondemand.co/etsy-vs-shopify-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch) · [TikTok Shop POD](https://bestprintondemand.co/tiktok-shop-print-on-demand?utm_source=github&utm_medium=mcp-readme&utm_campaign=jan2027-pod-launch)
- **Free Standalone Calculator & Sheet:** [GitHub Pages Calculator](https://founden-bot.github.io/print-on-demand-benchmark-2027/) · [Excel/Google Sheets Workbook (.xlsx)](https://founden-bot.github.io/print-on-demand-benchmark-2027/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx)

Some of the links on BestPrintOnDemand are from our partners. We might earn a commission if you click one.

## Tools for sellers

Use `tools/list` for the current tool names and inputs. The [full list](plugin/README.md) includes sample planning and seasonal comparisons.

- `plan_pod_sample_order` compares a test print with regular customer pricing and explains when discounts apply.
- `compare_q1_pod_margins_and_fulfillment` estimates profit and delivery windows for seasonal products.
- `calculate_pod_net_profit`: exact base garment + shipping + itemized Etsy/Shopify/TikTok/Sellfy fees + Break-Even ROAS + shareable PNG breakdown card (`ui://bestprintondemand/net-profit-2.html`).
- `get_product_costs`: live US delivered costs & sample terms across all tracked suppliers.
- `compare_suppliers`: matched head-to-head catalog comparison (e.g., Printful vs Printify).
- `check_shop_listings`: paste up to 50 listings to find margin leaks and lower-cost blanks.
- `get_pod_benchmark_2027`: live 2027 base-cost, shipping-speed SLA & US/EU/UK tariff benchmark.
- `plan_q1_seasonal_launch`: Q1 & Valentine's 2027 upload dates, cutoffs & campaign net profit.

Published in the Official MCP Registry as `co.bestprintondemand/print-on-demand-costs`.

## Agent Discovery & Registries

- **Official MCP Registry:** `co.bestprintondemand/print-on-demand-costs`
- **Glama:** https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs
- **Agent Nexus:** https://agentnexus.app/registry/bestprintondemand-mcp
- **A2A Agent Card:** https://bestprintondemand.co/.well-known/agent.json (submitted to A2A Registry)
- **OpenAPI specification:** https://bestprintondemand.co/openapi.json

## European Local-Fulfillment Editions & 2027 Supplier Awards

- **Germany (DE):** https://bestprintondemand.co/de/printful-vs-printify
- **France (FR):** https://bestprintondemand.co/fr/printful-vs-printify
- **Spain (ES):** https://bestprintondemand.co/es/printful-vs-printify
- **Netherlands (NL):** https://bestprintondemand.co/nl/printful-vs-printify
- **Italy (IT):** https://bestprintondemand.co/it/printful-vs-printify
- **2027 POD Supplier Awards & Free Badges:** https://bestprintondemand.co/print-on-demand-awards
