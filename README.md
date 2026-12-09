# BestPrintOnDemand MCP Server

[![BestPrintOnDemand MCP connector](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs/badges/score.svg)](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs)

Free, keyless, read-only remote **Model Context Protocol (MCP)** server serving live US print-on-demand supplier base costs, first-item shipping rates, landed totals, net profit after marketplace fees (Etsy, Shopify, TikTok Shop, Amazon, eBay, Walmart), delivery lead times, and Christmas holiday shipping cutoffs across Printify, Printful, Gelato, CustomCat, Tapstitch, and peer fulfillment networks.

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

## Available Tools (6)

| Tool | Description |
| :--- | :--- |
| `find_products` | Search the tracked POD catalog by product type or blank (e.g. Bella+Canvas 3001, Gildan 18500, 11oz mug, framed poster) and return slugs plus lowest live US landed cost. |
| `get_product_costs` | Return live US base cost, shipping, landed total, paid-plan discounts, and net profit after channel fees for a product across suppliers. |
| `compare_suppliers` | Side-by-side head-to-head comparison of any two POD suppliers across every shared like-for-like blank and print method. |
| `get_price_changes` | Return recent verified base-cost and shipping changes recorded by the hourly live supplier feed. |
| `get_holiday_deadlines` | Return published seasonal Christmas order cutoff dates by supplier, print provider, and shipping speed beside USPS send-by dates. |
| `get_delivery_times` | Return current production lead times and door-to-door US shipping estimates for Printful, Printify, and peers. |

## Try It Online (Glama)

Browse the live tool schemas, check the connector quality score, or test live queries in [MCP Inspector on Glama](https://glama.ai/mcp/connectors/co.bestprintondemand/print-on-demand-costs).

## Live Web Reference & Margin Calculators

- [Live POD Base Costs & Landed Totals](https://bestprintondemand.co/base-costs)
- [Etsy vs Shopify Print-on-Demand Margins](https://bestprintondemand.co/etsy-vs-shopify-print-on-demand)
- [TikTok Shop Print-on-Demand Margins & US Suppliers](https://bestprintondemand.co/tiktok-shop-print-on-demand)
- [Verified Print-on-Demand Discount Codes & Savings](https://bestprintondemand.co/print-on-demand-discounts)
- [Free Print-on-Demand Sites ($0/month)](https://bestprintondemand.co/free-print-on-demand)
- [2026 Holiday Order Deadlines](https://bestprintondemand.co/holiday-deadlines)

## Open Dataset Mirrors (CC BY 4.0)

- [Zenodo DOI](https://doi.org/10.5281/zenodo.23102289)
- [Hugging Face Datasets](https://huggingface.co/datasets/bestprintondemand/print-on-demand-costs)
- [Kaggle Dataset](https://www.kaggle.com/datasets/robinvale/print-on-demand-supplier-costs-us)

## License

MIT for client configuration and documentation in this repository. Public pricing dataset snapshots are published under CC BY 4.0 at https://bestprintondemand.co/data.

## Discovery & Standards

- **SEP-1649 MCP Server Card:** `https://bestprintondemand.co/.well-known/mcp/server-card.json`
- **A2A Agent Card:** `https://bestprintondemand.co/.well-known/agent-card.json`
- **OpenAPI 3.1 Spec:** `https://bestprintondemand.co/openapi.json`
- **LLMs Index:** `https://bestprintondemand.co/llms.txt`
- **Full JSON Dataset:** `https://bestprintondemand.co/data.json`

## Live Cost & Margin Guides

- [Printify vs Gelato (Live US Costs & Margins)](https://bestprintondemand.co/blog/printify-vs-gelato)
- [Printful vs Gelato (Live US Costs & Margins)](https://bestprintondemand.co/blog/printful-vs-gelato)
- [Tapstitch Review & Los Angeles Pricing](https://bestprintondemand.co/blog/tapstitch-review-and-pricing)
- [CustomCat vs Printify (Mugs & Pro vs Premium)](https://bestprintondemand.co/blog/customcat-vs-printify)
- [Print-on-Demand Profit Margins (Etsy, Shopify & TikTok Shop)](https://bestprintondemand.co/blog/print-on-demand-profit-margins)
- [TikTok Shop Print on Demand Hub](https://bestprintondemand.co/tiktok-shop-print-on-demand)
- [Print-on-Demand Discount Codes & Verified Savings](https://bestprintondemand.co/print-on-demand-discounts)
- [Print on Demand vs Dropshipping (Unit Economics & Margins)](https://bestprintondemand.co/blog/print-on-demand-vs-dropshipping)
- [Best Print on Demand for Beginners ($0/Month Playbook)](https://bestprintondemand.co/blog/best-print-on-demand-for-beginners)
- [Best Print on Demand for WooCommerce, Wix & Squarespace](https://bestprintondemand.co/blog/print-on-demand-for-woocommerce-and-wix)
- [Best Print on Demand for Embroidery & All-Over Print (AOP)](https://bestprintondemand.co/blog/best-print-on-demand-for-all-over-print-and-embroidery)
- [Interactive Print-on-Demand Profit Calculator (17 Products x 7 Channels)](https://bestprintondemand.co/print-on-demand-profit-calculator)
- [Printify Premium vs Printful Growth vs CustomCat PRO (Break-Even Math)](https://bestprintondemand.co/blog/printify-premium-vs-printful-growth)
- [Best Print on Demand for UK & Europe (Local Fulfillment, VAT & GPSR)](https://bestprintondemand.co/blog/best-print-on-demand-for-uk-and-europe)

### Newest Live Buyer Guides (2026-2027)

- [Printify vs Printful vs Gelato (3-Way Live Comparison)](https://bestprintondemand.co/blog/printify-vs-printful-vs-gelato)
- [Printify Premium vs Printful Growth (Breakeven Math)](https://bestprintondemand.co/blog/printify-premium-vs-printful-growth)
- [Best Print on Demand for UK & Europe (VAT & GPSR)](https://bestprintondemand.co/blog/best-print-on-demand-for-uk-and-europe)
- [Best Print on Demand for Canada & Australia (Local Fulfillment)](https://bestprintondemand.co/blog/best-print-on-demand-for-canada-and-australia)

### Interactive Calculators, Discovery Manifests & More Guides

- [Interactive Print-on-Demand Profit Calculator (17 SKUs x 7 Channels)](https://bestprintondemand.co/print-on-demand-profit-calculator)
- [Verified POD Discounts & Interactive Paid Plan Breakeven Calculator](https://bestprintondemand.co/print-on-demand-discounts)
- [Standard MCP Discovery Manifest (`/.well-known/mcp.json`)](https://bestprintondemand.co/.well-known/mcp.json)
- [Best Print on Demand for Comfort Colors 1717 & Streetwear](https://bestprintondemand.co/blog/best-print-on-demand-for-comfort-colors-and-streetwear)
- [Best Print on Demand for Creators, YouTubers & Merch](https://bestprintondemand.co/blog/best-print-on-demand-for-creators-and-merch)
- [Best Eco-Friendly & Sustainable Print on Demand](https://bestprintondemand.co/blog/best-print-on-demand-for-eco-friendly-apparel)
- [Best Print on Demand for Personalized Gifts (Etsy & Shopify)](https://bestprintondemand.co/blog/best-print-on-demand-for-personalized-gifts)
- [Best Print on Demand for Fitness, Gym & Activewear](https://bestprintondemand.co/blog/best-print-on-demand-for-fitness-and-activewear)
- [Best Print on Demand for Baby, Kids & Family Matching Apparel](https://bestprintondemand.co/blog/best-print-on-demand-for-baby-and-kids)
- [Best Print on Demand for Pet Products & Custom Pet Portraits](https://bestprintondemand.co/blog/best-print-on-demand-for-pet-products)
- [Gooten vs Printify & Printful (Live US Costs & Alternatives)](https://bestprintondemand.co/blog/gooten-vs-printify-and-printful)
- [SPOD (Spreadconnect) vs Printify & Printful](https://bestprintondemand.co/blog/spod-spreadconnect-vs-printify-and-printful)
- [Printify Promo Code & Premium Discount Guide](https://bestprintondemand.co/blog/printify-promo-code-and-discounts)
- [Printful Promo Code, Sample Discount & Growth Guide](https://bestprintondemand.co/blog/printful-promo-code-and-discounts)
- [Gelato Promo Code & 30% First-Sample Discount Guide](https://bestprintondemand.co/blog/gelato-promo-code-and-sample-discount)

### Latest Supplier & Promo Guides
- [CustomCat Promo Code & PRO Plan Discount Guide](https://bestprintondemand.co/blog/customcat-promo-code-and-pro-discount)
- [Tapstitch Promo Code, Welcome Offer & Streetwear Discounts](https://bestprintondemand.co/blog/tapstitch-promo-code-and-welcome-offer)
- [Best Redbubble & TeePublic Alternatives (Higher Margins)](https://bestprintondemand.co/blog/redbubble-and-teepublic-alternatives)
- [Printful vs CustomCat (Live US Costs & DIGISOFT)](https://bestprintondemand.co/blog/printful-vs-customcat)
- [Sellfy vs Shopify for Print on Demand](https://bestprintondemand.co/blog/sellfy-vs-shopify-for-print-on-demand)
- [Best Teespring (Spring) Alternatives](https://bestprintondemand.co/blog/teespring-spring-alternatives)
- [Apliiq vs Tapstitch & Printful (Private-Label Streetwear)](https://bestprintondemand.co/blog/apliiq-vs-tapstitch-and-printful)
- [Awkward Styles vs Printify & Printful](https://bestprintondemand.co/blog/awkward-styles-vs-printify-and-printful)
- [Best ShineOn Alternatives for Personalized Gifts](https://bestprintondemand.co/blog/shineon-alternatives-print-on-demand)
- [Etsy Offsite Ads Print-on-Demand Profit Guide (15% & 12% Math)](https://bestprintondemand.co/blog/etsy-offsite-ads-print-on-demand-profit)
- [Printify Pop-Up Store Review ($0/Month Storefront)](https://bestprintondemand.co/blog/printify-pop-up-store-review)
- [Print-on-Demand Shipping Times Compared](https://bestprintondemand.co/blog/print-on-demand-shipping-times-compared)
- [How to Price Print-on-Demand T-Shirts & Hoodies](https://bestprintondemand.co/blog/how-to-price-print-on-demand-t-shirts-and-hoodies)
- [Print-on-Demand Sample Orders Compared (Gelato 30% Off & Tapstitch 10% + $20)](https://bestprintondemand.co/blog/print-on-demand-samples-guide)
- [Bella+Canvas 3001 & Gildan 18500 Print-on-Demand Costs](https://bestprintondemand.co/blog/bella-canvas-3001-and-gildan-18500-pod-costs)
- [How to Connect Printify to Etsy & Shopify](https://bestprintondemand.co/blog/how-to-connect-printify-to-etsy-and-shopify)
- [Print-on-Demand Break-Even ROAS for Facebook & TikTok Ads](https://bestprintondemand.co/blog/print-on-demand-facebook-and-tiktok-ads-roas)
- [Last-Minute Christmas Print-on-Demand Suppliers (Dec 2026 Cutoffs)](https://bestprintondemand.co/blog/last-minute-christmas-print-on-demand-2026)
- [Printify Choice Review & Live Pricing Comparison](https://bestprintondemand.co/blog/printify-choice-review-and-pricing)
- [Sellfy Promo Code, Annual Plan Discount & Pricing Guide](https://bestprintondemand.co/blog/sellfy-promo-code-and-pricing-discounts)
- [Prodigi vs Gelato & Printful (Wall Art, Global Labs & Live US Costs)](https://bestprintondemand.co/blog/prodigi-vs-gelato-and-printful)
- [Best Amazon Merch on Demand Alternatives (No Invite Wait & Higher Margins)](https://bestprintondemand.co/blog/amazon-merch-on-demand-alternatives)
- [Gildan 5000 vs Bella+Canvas 3001 vs Comfort Colors 1717 (Live POD Costs)](https://bestprintondemand.co/blog/gildan-5000-vs-bella-canvas-3001-vs-comfort-colors-1717)
- [Best Society6 & Zazzle Alternatives (Keep Full Wall Art & Gift Margins)](https://bestprintondemand.co/blog/society6-and-zazzle-alternatives)
- [Fourthwall vs Sellfy, Printify & Printful (Creator Merch Costs Compared)](https://bestprintondemand.co/blog/fourthwall-vs-sellfy-and-printify)
- [DTG vs DTF vs Embroidery in Print on Demand (Costs & Durability)](https://bestprintondemand.co/blog/dtg-vs-dtf-vs-embroidery-print-on-demand)
- [Teelaunch vs Printify, Printful & CustomCat (Live US Costs & Margins)](https://bestprintondemand.co/blog/teelaunch-vs-printify-and-printful)
- [Best Print-on-Demand Stack for Etsy, Shopify & TikTok Shop](https://bestprintondemand.co/blog/best-etsy-and-shopify-pod-tools)
- [Etsy Print-on-Demand Fee & Profit Calculator (6.5% + Offsite Ads 15%/12%)](https://bestprintondemand.co/etsy-print-on-demand-calculator)
- [Shopify Print-on-Demand Fee & Profit Calculator (2.9% + $0.30 & ROAS)](https://bestprintondemand.co/shopify-print-on-demand-calculator)
- [TikTok Shop Print-on-Demand Fee & Profit Calculator (6%/8% & US SLA)](https://bestprintondemand.co/tiktok-shop-profit-calculator)
## 2026-2027 Live Calculators, Holiday Cutoffs & Open Datasets

- **2027 POD Store Launch Cost & Stack Planner:** https://bestprintondemand.co/start-print-on-demand-2027
- **2026 Holiday Shipping Deadlines:** https://bestprintondemand.co/holiday-deadlines
- **Etsy vs Shopify Live Margin Comparison:** https://bestprintondemand.co/etsy-vs-shopify-print-on-demand
- **TikTok Shop US Print-on-Demand Margins:** https://bestprintondemand.co/tiktok-shop-print-on-demand
- **Verified POD Discounts & Paid Plan Breakeven:** https://bestprintondemand.co/print-on-demand-discounts
- **Open Dataset (2026-12-05 snapshot, 334 offers, CC BY 4.0):**
  - Hugging Face: https://huggingface.co/datasets/bestprintondemand/print-on-demand-costs
  - Kaggle: https://www.kaggle.com/datasets/robinvale/print-on-demand-supplier-costs-us
  - Zenodo DOI: https://doi.org/10.5281/zenodo.24854552

## New in v1.3.0: Global 5-Region SKU Margin Tool & 2027 Open Dataset

- **New MCP Tool `compare_pod_sku_margin`** (REST alias: `GET https://bestprintondemand.co/api/v1/sku-margin`; Streamable HTTP alias: `https://bestprintondemand.co/api/mcp`): Compare live 2027 delivered costs (base + local/regional shipping), local fulfillment status, channel fees, net profit per order, margin %, and Break-Even ROAS across **6 core POD SKUs** (Gildan 5000, Bella+Canvas 3001, Gildan 18500 hoodie, 11oz ceramic mug, 18x24 framed poster, cotton tote) and **5 destination regions** (US, UK, EU, CA, AU) for Etsy, Etsy Offsite Ads, Shopify, TikTok Shop, and Sellfy.
- **Interactive 5-Region SKU Matrix:** https://bestprintondemand.co/tools/sku-compare
- **39 Q1 2027 Micro-Niche POD Launch Blueprints:** https://bestprintondemand.co/blueprints
- **Open CC BY 4.0 2027 Global Delivered-Cost & Etsy/Shopify/TikTok Margin Dataset:** https://github.com/founden-bot/pod-delivered-costs-2027
## 2027 Live POD Product-Margin Hubs & Verified Seller Offers

Explore the live interactive margin tables, 5-channel fee stress tests (Etsy, Etsy 15% Offsite Ads, Shopify, TikTok Shop, Sellfy), and active verified sample/trial offers powered by this dataset:

- **All 15 2027 POD Product-Margin Hubs:** https://bestprintondemand.co/margins
- **2027 Verified Promo Codes & Free-Trial Hub (22 active offers):** https://bestprintondemand.co/codes
- **Core Product Hubs:** [Hoodies](https://bestprintondemand.co/margins/hoodies-2027) | [Bella+Canvas 3001](https://bestprintondemand.co/margins/bella-canvas-3001-2027) | [Canvas & Wall Art](https://bestprintondemand.co/margins/canvas-wall-art-2027) | [Phone Cases](https://bestprintondemand.co/margins/phone-cases-2027) | [Ceramic Mugs](https://bestprintondemand.co/margins/ceramic-mugs-2027) | [Tote Bags](https://bestprintondemand.co/margins/tote-bags-2027) | [Embroidery](https://bestprintondemand.co/margins/embroidery-2027) | [All-Over Print](https://bestprintondemand.co/margins/all-over-print-2027) | [Pet Products](https://bestprintondemand.co/margins/pet-products-2027)
- **Regional & Channel Hubs:** [Etsy US](https://bestprintondemand.co/margins/etsy-us-delivered-margins-2027) | [Etsy UK (GBP)](https://bestprintondemand.co/margins/etsy-uk-delivered-margins-2027) | [Etsy EU (EUR)](https://bestprintondemand.co/margins/etsy-eu-delivered-margins-2027) | [Etsy Germany (DE)](https://bestprintondemand.co/margins/etsy-germany-delivered-margins-2027) | [Etsy Australia (AUD)](https://bestprintondemand.co/margins/etsy-australia-delivered-margins-2027) | [Shopify vs Etsy](https://bestprintondemand.co/margins/shopify-vs-etsy-pod-margins-2027)

## New in v1.4.0: `calculate_pod_net_profit` Tool & Multi-Channel Calculator

Compute per-unit net profit, net margin %, Break-Even ROAS, monthly & annual net profit, annual supplier margin savings, and annual Etsy-to-Shopify channel savings across **6 sales channels** (Etsy, Etsy 15% Offsite Ads, Shopify, TikTok Shop, Sellfy 0% fee) and **5 shipping regions** (US, UK, EU, DE, AU):

- **MCP Tool:** `calculate_pod_net_profit` on `https://bestprintondemand.co/mcp` (`https://bestprintondemand.co/api/mcp`)
- **Direct REST Endpoint:** `https://bestprintondemand.co/api/v1/net-profit?sku=unisex-tee&retail_price=28&channel=etsy&region=US&monthly_orders=60`
- **Interactive Web Calculator:** https://bestprintondemand.co/tools/profit-calculator
## New in v1.4.0+ (2026-12-09): 9th Live MCP Tool, 12 Head-to-Head Showdowns & EU-VAT Hubs

- **New MCP Tool & REST Endpoint (`calculate_subscription_roi` / `GET /api/v1/subscription-roi`):** Exact monthly order break-even volume and net annual savings for Printify Premium, Gelato+, Printful Growth, and Shopify Basic vs Etsy. Interactive calculator: https://bestprintondemand.co/tools/subscription-roi
- **12 Head-to-Head Supplier & Channel Showdowns:** https://bestprintondemand.co/vs
- **18-Blank Live Margin Catalog (US & EU, 1-Click CSV Export):** https://bestprintondemand.co/catalog (CSV/JSON snapshot in `data/2027-pod-blank-sku-margins.csv` & `.json`)
- **Localized EU-VAT Hubs:** [Germany 19% MwSt (/de)](https://bestprintondemand.co/de) | [Spain 21% IVA (/es)](https://bestprintondemand.co/es) | [France 20% TVA (/fr)](https://bestprintondemand.co/fr) | [Netherlands 21% BTW (/nl)](https://bestprintondemand.co/nl)
