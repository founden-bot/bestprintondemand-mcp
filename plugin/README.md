# BestPrintOnDemand Plugin for Claude

Connect Claude to BestPrintOnDemand to compare live print-on-demand garment base costs, shipping rates, cross-border duties, and itemized net profit after Etsy, Shopify, TikTok Shop, WooCommerce, and Sellfy fees across Printify, Printful, Gelato, Tapstitch, CustomCat, Inkthreadable, PrintKK, Podbase, Printed Mint, and more.

## What this plugin includes

- **Remote MCP server (`bestprintondemand`):** Public Streamable HTTP MCP server requiring no account and no API key, with read-only tools. Use `tools/list` for the current catalog.
- **Skill (`compare-print-on-demand-suppliers`):** Guides Claude to check live supplier costs and shipping rates before quoting prices, compare matched blanks side by side, and calculate what a sale leaves after channel fees.
- **Skill (`print-on-demand-shop`):** Guides Claude through planning a new print-on-demand shop, auditing existing listings for low margins, and pulling listing facts, return policies, and order deadlines from live data.

## Included tools

### Product and supplier cost lookup

- `find_products`: Search the catalog of print-on-demand products and named blanks such as Bella+Canvas 3001.
- `get_product_costs`: Get a product's live delivered costs and sample terms by supplier.
- `compare_suppliers`: Compare two print-on-demand suppliers head to head across matched products.
- `get_price_changes`: Retrieve recent supplier price changes across tracked products.
- `get_blank_size_chart`: Get size measurements and available colors for a named blank garment.
- `find_blank_garment_profit`: Compare what one sale of a blank garment leaves across suppliers for buyers in the US, UK, or EU.
- `get_pod_category_margin_benchmark`: Compare print cost, delivery, and profit across a product category.
- `get_pod_niche_sku_profit_hub`: Check what the main product of a print-on-demand niche costs today at each supplier.
- `match_pod_fulfillment_supplier`: Match a print-on-demand supplier to a target market, sales channel, product type, and priority.

### Profit, pricing, and fee calculators

- `calculate_pod_net_profit`: Calculate per-order net profit, itemized channel fees, break-even ad return, and annual savings.
- `calculate_marketplace_margin`: Calculate itemized marketplace fees (listing, transaction, Offsite Ads, payment processing) and net margin.
- `compare_pod_sku_margin`: Compare global delivered SKU cost and net margin across suppliers.
- `get_product_profit_hub`: Compare what one sale of a product leaves on Shopify, Etsy, and TikTok Shop by supplier.
- `compare_pod_channel_fees`: Compare Etsy, Shopify, and TikTok Shop fees across 1, 100, and 500 monthly orders.
- `simulate_channel_fee_margins`: Simulate marketplace fees and per-order net profit across Etsy, Shopify, TikTok Shop, and WooCommerce.
- `optimize_pod_retail_price`: Calculate the retail price needed to keep a target profit margin.
- `compare_supplier_and_shop_platform_profit`: Compare a supplier and sales platform combination by full-year net profit.
- `estimate_pod_store_migration_profit`: Compare what the same T-shirt sales leave on a marketplace versus an independent store.
- `calculate_marketplace_migration_gain`: Compare monthly profit on marketplaces (Redbubble, TeePublic, Amazon Merch, Zazzle, Threadless) versus an independent store.
- `calculate_subscription_roi`: Calculate break-even order volume for Printify Premium, Gelato+, Printful Growth, and Shopify plans.
- `calculate_pod_plan_breakeven`: Calculate multi-product subscription break-even across paid supplier plans.
- `advise_merch_plan_upgrade`: Determine whether a seller's order mix justifies upgrading from a free plan to a paid supplier tier.
- `calculate_branding_aov_uplift`: Estimate the cost of custom neck labels, pack-ins, and branded packaging at each supplier.

### Shop planning, listing audits, and seller operations

- `plan_etsy_or_shopify_shop_start`: Estimate startup costs, supplier fit, and first-product margins for launching a shop.
- `get_niche_product_ideas_with_profit`: Suggest products for a niche with live supplier costs and per-sale profit.
- `check_shop_listings`: Audit up to 50 existing store listings to flag low-margin items and lower-cost supplier alternatives.
- `get_facts_for_product_listing`: Return fabric, fit, sizing, and care facts for writing accurate product listings.
- `get_shop_return_and_refund_policy`: Retrieve supplier defect and return rules to draft a shop return policy.
- `compare_etsy_keyword_design_mockup_tools`: Compare pricing for research, design, and mockup tools used by print-on-demand sellers.
- `get_llc_cost_for_etsy_shop_by_state`: Show US state LLC filing fees and annual costs for print-on-demand sellers.
- `get_price_for_custom_team_or_event_shirts`: Estimate pricing for custom group, team, school, or event apparel and merch orders.
- `compare_heat_press_at_home_with_print_on_demand`: Compare per-shirt unit economics of home heat pressing versus print on demand.
- `plan_pod_sample_order`: Compare sample order costs and available sample discounts across suppliers.
- `optimize_pod_bulk_sample_order`: Compare costs for sample runs and first small-batch orders across suppliers.

### Shipping, duties, tax, and regional fulfillment

- `get_delivery_times`: Retrieve production and shipping delivery windows by supplier and destination.
- `route_pod_shipping_zone`: Compare delivered pricing for a product across suppliers shipping to the US, UK, EU, Canada, or Australia.
- `get_pod_regional_fulfillment_hub`: Compare local fulfillment delivered costs in the US, UK, EU, Canada, or Australia.
- `calculate_pod_shipping_vat`: Calculate delivered cost including shipping and VAT for US, UK, EU, Canada, or Australia buyers.
- `get_pod_import_charges`: Check import duties on cross-border orders and identify suppliers fulfilling inside the buyer's market.
- `calculate_etsy_combined_shipping`: Calculate multi-item combined shipping totals and Etsy shipping shortfalls on US Printful and Printify orders.
- `check_supplier_sales_tax`: Check how US sales tax applies to wholesale print-on-demand orders by supplier.

### Mockups, design, and print quality

- `make_free_tshirt_or_hoodie_mockup`: Generate product mockups for a T-shirt, hoodie, mug, tote bag, poster, or canvas.
- `make_free_tshirt_design_with_your_words`: Create a text-based shirt design layout or shirt phrase ideas for an occasion.
- `check_pod_print_dpi`: Check artwork DPI pass or fail status and upscale requirements by blank print area.

### Seasonal planning and benchmarks

- `compare_q1_pod_margins_and_fulfillment`: Compare profit, production times and estimated order deadlines for seasonal products.

- `get_holiday_deadlines`: Retrieve holiday order cutoff dates by supplier and destination.
- `plan_q1_seasonal_launch`: Plan Q1 and spring seasonal launch dates, shipping cutoffs, and campaign net profit.
- `get_pod_benchmark_2027`: Access the 2027 base-cost, shipping-speed, and tariff benchmark dataset.

Some of the links on BestPrintOnDemand are from our partners. We might earn a commission if you click one.

## Data handling and disclosures

- **Minimal data sent:** Only the explicit product names, blank names, prices, countries, or store listing lines you ask to check are sent to the BestPrintOnDemand MCP server. No workspace files, code, or account credentials are transmitted.
- **Read-only, no orders or advice:** All tools are read-only. The plugin does not place orders, create supplier accounts, modify store listings, or provide tax, legal, or trademark advice.
- **Privacy, terms, and support:** The Privacy Policy, Terms of Service, and support contact are published on the BestPrintOnDemand website.
