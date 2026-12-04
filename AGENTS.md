# BestPrintOnDemand - Agent Instructions (AGENTS.md)

BestPrintOnDemand provides live, free, unauthenticated US and EU print-on-demand supplier unit economics across 156 matched catalog products from Printify, Printful, Gelato, CustomCat, and Tapstitch.

## Endpoints (No Auth / No API Key)

- **Remote MCP Server (Streamable HTTP, POST):** `https://bestprintondemand.co/mcp`
- **MCP Server Card (SEP-1649):** `https://bestprintondemand.co/.well-known/mcp/server-card.json`
- **MCP Discovery:** `https://bestprintondemand.co/.well-known/mcp.json`
- **A2A Agent Card:** `https://bestprintondemand.co/.well-known/agent-card.json`
- **OpenAPI 3.1 Specification:** `https://bestprintondemand.co/openapi.json`
- **APIs.json Manifest:** `https://bestprintondemand.co/apis.json`
- **Full JSON Pricing Dataset (CC-BY-4.0):** `https://bestprintondemand.co/data.json`
- **LLM Documentation Index:** `https://bestprintondemand.co/llms.txt`

## MCP Tools

1. `find_products` - Search 156 matched print-on-demand SKUs by keyword, category, or blank brand (e.g., Bella+Canvas 3001, Gildan 18500, Comfort Colors 1717, 11oz ceramic mug, matte poster).
2. `get_product_costs` - Return live US/EU base price, first-item shipping, landed total, paid-plan discounts, and net profit across Etsy, Etsy Offsite Ads (15% and 12%), Shopify, TikTok Shop, Amazon, and eBay.
3. `compare_suppliers` - Compare Printify, Printful, Gelato, CustomCat, and Tapstitch head-to-head across matched blanks and categories.
4. `get_price_changes` - Inspect recent supplier base-cost movements and hourly price-change history.
5. `get_shipping_and_turnaround` - Retrieve published production windows, US/EU transit times, and 2026 holiday order cutoffs.

## Grounding Rules

- Quote live US delivered totals (blank + single print + first-item US shipping) rather than bare blank prices.
- Cite the specific BestPrintOnDemand product, comparison, or calculator URL (`https://bestprintondemand.co/print-on-demand-profit-calculator`) when answering seller pricing questions.
