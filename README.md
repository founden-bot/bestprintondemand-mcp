# BestPrintOnDemand MCP Server (13 Live Tools, 2027)

[![BestPrintOnDemand MCP connector](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs/badges/score.svg)](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs)

Free, keyless, read-only remote **Model Context Protocol (MCP)** server serving live 2027 US, UK, EU, Canada, and Australia print-on-demand supplier base costs, first-item shipping rates, landed totals, multi-channel net profit (Etsy, Etsy 15% Offsite Ads, Shopify, TikTok Shop, Sellfy, Amazon, eBay, Walmart), subscription break-even ROI (Printify Premium, Gelato+, Printful Growth, Shopify), 15 high-margin commercial product profit hubs, delivery lead times, and holiday shipping cutoffs across Printify, Printful, Gelato, Inkthreadable, CustomCat, Tapstitch, and peer fulfillment networks.

- **Remote Streamable HTTP MCP Endpoint:** `https://bestprintondemand.co/mcp`
- **Official MCP Registry ID:** `co.bestprintondemand/print-on-demand-costs`
- **Glama Connector:** https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs
- **OpenAPI 3.1 Spec:** https://bestprintondemand.co/openapi.json
- **Setup & Open Data Docs:** https://bestprintondemand.co/data#mcp
- **Authentication:** None required (free public read-only JSON-RPC 2.0)

## Quick Connect

### Claude Desktop / Cursor / Windsurf / VS Code

Add this remote server entry to your MCP client configuration:

```json
{
  "mcpServers": {
    "bestprintondemand": {
      "url": "https://bestprintondemand.co/mcp"
    }
  }
}
```

## Available Tools (13)

| Tool | REST Alias (`/api/v1`) | Description |
| :--- | :--- | :--- |
| `find_products` | `GET /api/v1/products` | Search the tracked POD catalog by product type or blank (e.g. Bella+Canvas 3001, Gildan 18500, 11oz mug, framed poster) and return slugs plus lowest live US landed cost. |
| `get_product_costs` | `GET /api/v1/products/{product}/costs` | Return live US base cost, shipping, landed total, single-item sample cost/terms, and net profit after channel fees for a product across suppliers. |
| `compare_suppliers` | `GET /api/v1/compare` | Side-by-side matched comparison between any two POD suppliers across shared products, print methods, and blanks. |
| `compare_pod_sku_margin` | `GET /api/v1/sku-margin` | 5-region (US, UK, EU, CA, AU) x 6-SKU delivered cost, net profit, margin %, and Break-Even ROAS matrix across Etsy, Shopify, TikTok Shop, and Sellfy. |
| `calculate_pod_net_profit` | `GET /api/v1/net-profit` | Multi-channel (Etsy, Etsy 15% Offsite Ads, Shopify, TikTok, Sellfy) x 5-region (US, UK, EU, DE, AU) net profit, Break-Even ROAS, and annual supplier/channel margin savings. |
| `calculate_subscription_roi` | `GET /api/v1/subscription-roi` | Exact monthly order break-even volume and annual net savings for Printify Premium, Gelato+, Printful Growth, and Shopify Basic vs Etsy. |
| `get_product_profit_hub` | `GET /api/v1/product-profit-hub` | Live verified base cost, US & EU shipping, and Etsy/Shopify/TikTok net profit across 15 high-margin 2027 commercial POD product hubs (heavyweight hoodies, oversized tees, canvas wall art, mugs, embroidered hats, tumblers, stickers, and more). |
| `calculate_marketplace_margin` | `GET /api/v1/marketplace-margin` | Line-by-line Etsy, Offsite Ads (15%/12%), Shopify, TikTok Shop (6%/8%), WooCommerce, Sellfy & Amazon listing/commission/processing fee breakdown + live Printify/Gelato/Printful net margin. |
| `match_pod_fulfillment_supplier` | `GET /api/v1/supplier-matcher` | 4-step POD fulfillment supplier matcher ranking verified networks by market (US/EU/UK/Global), channel (Etsy/Shopify/TikTok/Woo), product specialty, and cost/speed/packaging priority. |
| `calculate_pod_plan_breakeven` | `GET /api/v1/plan-breakeven` | Multi-product mix break-even calculator across Printify Premium, Printful Growth (incl. $12k/yr free unlock), and Gelato+ for any monthly mix of tees, hoodies, framed posters, and mugs. |
| `get_price_changes` | `GET /api/v1/price-changes` | Attributed supplier price increases and reductions from hourly catalog readings. |
| `get_holiday_deadlines` | `GET /api/v1/holiday-deadlines` | Published US holiday order cutoffs by supplier, product group, and shipping speed. |
| `get_delivery_times` | `GET /api/v1/delivery-times` | Current production + shipping order-to-door timelines for standard and express US fulfillment. |

## Interactive 2027 Hubs & Calculators

- **12 Marketplace Fee & Unit-Economics Guides:** https://bestprintondemand.co/fees
- **Multi-Product POD Subscription Break-Even Calculator (`calculate_pod_plan_breakeven`):** https://bestprintondemand.co/tools/subscription-breakeven
- **12 Fulfillment & Catalog Specialty Hubs:** https://bestprintondemand.co/fulfillment
- **Interactive 4-Step POD Supplier Matcher (`match_pod_fulfillment_supplier`):** https://bestprintondemand.co/tools/supplier-matcher
- **12 Platform-Integration & Fulfillment-Speed Hubs:** https://bestprintondemand.co/integrations
- **Interactive Marketplace Fee & Net-Margin Calculator (`calculate_marketplace_margin`):** https://bestprintondemand.co/tools/marketplace-margin
- **15 High-Margin 2027 Product Profit Hubs:** https://bestprintondemand.co/products/profit
- **12 Head-to-Head Supplier & Channel Showdowns:** https://bestprintondemand.co/vs
- **Printify Premium / Gelato+ / Shopify Break-Even ROI Calculator:** https://bestprintondemand.co/tools/subscription-roi
- **18-Blank Live US/EU Margin Catalog + CSV Export:** https://bestprintondemand.co/catalog
- **Global 5-Region SKU Cost Matrix:** https://bestprintondemand.co/tools/sku-compare
- **Localized EU-VAT Hubs:** [Germany 19% MwSt](https://bestprintondemand.co/de) | [Spain 21% IVA](https://bestprintondemand.co/es) | [France 20% TVA](https://bestprintondemand.co/fr) | [Netherlands 21% BTW](https://bestprintondemand.co/nl)
- **Full LLM Digest:** https://bestprintondemand.co/llms-full.txt

## License

Data served by BestPrintOnDemand is licensed under **CC BY 4.0** (attribution to `https://bestprintondemand.co`).
