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
