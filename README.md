# BestPrintOnDemand MCP Server (34 Live Tools, 285 Products, 2027)

[![BestPrintOnDemand MCP connector](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs/badges/score.svg)](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs)

Free, keyless, read-only remote **Model Context Protocol (MCP)** server serving live 2027 print-on-demand supplier base costs, first-item shipping rates, landed totals, whole-shop CSV profit checks, US sales tax & resale certificate rules, supplier switching math, multi-channel net profit (Etsy, Shopify, TikTok Shop, WooCommerce, Sellfy, Amazon, eBay, Walmart), and subscription break-even ROI across **285 products** from Printify, Printful, Gelato, Tapstitch, CustomCat, PrintKK, Podbase, and peer fulfillment networks.

- **Remote Streamable HTTP MCP Endpoint:** `https://bestprintondemand.co/mcp`
- **Official MCP Registry ID:** `co.bestprintondemand/print-on-demand-costs`
- **Claude Connectors Directory:** https://claude.ai/directory/connectors/bestprintondemand
- **Glama Connector:** https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs
- **OpenAPI 3.1 Spec:** https://bestprintondemand.co/openapi.json
- **Public REST API:** https://bestprintondemand.co/api/v1
- **Full AI Discovery Index:** https://bestprintondemand.co/llms.txt
- **Open Data & Docs:** https://bestprintondemand.co/data#mcp
- **Authentication:** None required (free public read-only JSON-RPC 2.0)

## Quick Connect

### Claude Desktop / Cursor / Windsurf / VS Code

```json
{
  "mcpServers": {
    "bestprintondemand": {
      "url": "https://bestprintondemand.co/mcp"
    }
  }
}
```

## Highlighted Tools (34 Total)

| Tool | Endpoint | What it answers |
| :--- | :--- | :--- |
| `find_products` | `GET /api/v1/products` | Search 285 tracked POD products and garment blanks with live US landed prices |
| `get_product_costs` | `GET /api/v1/products/{product}/costs` | Full supplier cost breakdown (base, shipping, landed total, Etsy/Shopify/TikTok net profit) |
| `check_shop_listings` | `GET /api/v1/shop-check` | Paste up to 50 Etsy, Shopify or WooCommerce listings to see profit per item and cheaper suppliers |
| `check_supplier_sales_tax` | `GET /api/v1/sales-tax` | Whether Printify, Printful, Gelato, CustomCat or Tapstitch charges US sales tax by state & shop |
| `compare_suppliers` | `GET /api/v1/compare` | Head-to-head like-for-like cost wins across shared blanks |
| `get_price_changes` | `GET /api/v1/price-changes` | Hourly recorded supplier catalog price increases and cuts |
| `get_delivery_times` | `GET /api/v1/delivery-times` | Production + transit days by supplier and destination |
| `get_blank_size_chart` | `GET /api/v1/blanks/{blank}/size-chart` | Official garment measurements in inches and centimeters |
| `calculate_marketplace_margin` | `GET /api/v1/marketplace-margin` | Exact Etsy, Offsite Ads (12%/15%), Shopify, TikTok Shop, WooCommerce & Walmart fee math |
| `advise_merch_plan_upgrade` | `GET /api/v1/merch-plan-upgrade` | Break-even calculator for Printify Premium, Printful Growth ($12k waiver) and Gelato+ |
| `check_pod_print_dpi` | `GET /api/v1/print-dpi-checker` | 300 DPI print-area fit check for garments and wall art |

See all 34 live tools and schemas in [openapi.json](https://bestprintondemand.co/openapi.json) or test directly via [bestprintondemand.co/data](https://bestprintondemand.co/data#api).

## Key Live Reference Pages

- **Whole-shop CSV profit check:** https://bestprintondemand.co/etsy-shop-profit-check
- **Switch suppliers without breaking listings:** https://bestprintondemand.co/switch
- **Shop-specific supplier guides:** [WooCommerce](https://bestprintondemand.co/print-on-demand-for/woocommerce), [Wix](https://bestprintondemand.co/print-on-demand-for/wix), [Squarespace](https://bestprintondemand.co/print-on-demand-for/squarespace), [BigCommerce](https://bestprintondemand.co/print-on-demand-for/bigcommerce), [Big Cartel](https://bestprintondemand.co/print-on-demand-for/big-cartel), [Walmart](https://bestprintondemand.co/print-on-demand-for/walmart)
- **Buyer-group guides:** [YouTube Shopping](https://bestprintondemand.co/print-on-demand-for/youtube), [Company Swag](https://bestprintondemand.co/print-on-demand-for/company-swag), [Bands](https://bestprintondemand.co/print-on-demand-for/bands), [Nonprofits & Schools](https://bestprintondemand.co/print-on-demand-for/nonprofits), [Photographers](https://bestprintondemand.co/print-on-demand-for/photographers)
- **Worldwide shipping (44 countries) & 26 country guides:** https://bestprintondemand.co/print-on-demand-worldwide-shipping and https://bestprintondemand.co/print-on-demand-by-country
- **Open dataset (CC BY 4.0):** https://bestprintondemand.co/data.json

## License

Data and API responses are published under CC BY 4.0 with attribution to BestPrintOnDemand (https://bestprintondemand.co).

## Live Blank-SKU & Q1 2027 Profit Calculators (Web + Interactive MCP Cards)

Six MCP tools (`get_product_costs`, `compare_suppliers`, `find_products`, `check_shop_listings`, `calculate_pod_net_profit`, and `plan_q1_seasonal_launch`) render interactive MCP App cards inside Claude and ChatGPT with direct links to live blank-SKU calculators:

- [Multi-Channel 2027 POD Profit & ROAS Calculator (Etsy, Shopify, TikTok Shop, US/UK/EU/AU)](https://bestprintondemand.co/tools/profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [Gildan 18000 Crewneck Profit Calculator (Valentine's & Q1 Bestseller)](https://bestprintondemand.co/gildan-18000-profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [Comfort Colors 1717 & Heavyweight Streetwear Tee Calculator](https://bestprintondemand.co/comfort-colors-1717-profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [Tapstitch Heavyweight Streetwear Profit Calculator](https://bestprintondemand.co/tapstitch-profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [TikTok Shop US POD Profit Calculator (6% & 8% Fee Check)](https://bestprintondemand.co/tiktok-shop-profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [Inkthreadable UK & 20% VAT Profit Calculator (GBP)](https://bestprintondemand.co/inkthreadable-profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)
- [Q1 2027 Seasonal Launch & Shipping-SLA Margin Planner](https://bestprintondemand.co/tools/seasonal-launch-margin-planner?utm_source=github&utm_medium=readme&utm_campaign=mcp-q1-2027)

## Free Standalone Calculators & Embeddable Widgets (2027)

- **Live Standalone Calculator (GitHub Pages):** https://founden-bot.github.io/print-on-demand-benchmark-2027/ (Profit Margin, 2027 US/EU/UK Tariff Impact & US Shipping-Time Comparator powered by live hourly prices)
- **3-in-1 Embeddable Widget (Shopify Liquid, WordPress, Webflow, Notion):** https://bestprintondemand.co/embed
- **4-Tab Excel & Google Sheets Calculator (.xlsx):** https://bestprintondemand.co/downloads/pod-profit-tariff-shipping-2027.xlsx (plus live `=IMPORTDATA("https://bestprintondemand.co/pod-benchmark-2027.csv")`)
- **2027 Open Benchmark Dataset & MCP tool (`get_pod_benchmark_2027`):** https://bestprintondemand.co/print-on-demand-benchmark-2027
