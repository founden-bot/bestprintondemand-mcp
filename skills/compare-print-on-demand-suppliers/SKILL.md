---
name: compare-print-on-demand-suppliers
description: Compare what Printify, Printful, Gelato, Tapstitch, CustomCat, PrintKK and other print-on-demand suppliers charge for the same product, with shipping, and what a sale leaves on Etsy, Shopify or TikTok Shop. Use when someone asks which supplier is cheapest for a shirt, hoodie, mug, poster or a named blank such as Bella+Canvas 3001, "Printify or Printful", or how much profit a product makes at a price.
---

Answer with today's figures from the BestPrintOnDemand tools. Never quote a supplier price from memory: they change several times a year, and a figure that is a dollar out turns a profit into a loss.

## One product

1. Call `get_product_costs` with the product or blank. Add `sell_price` and `channel` when the person named a price or a shop. If a product name is not recognised, call `find_products` first.
2. Lead with the lowest delivered total among suppliers that print the same blank the same way, then the runner-up and the difference.
3. If a cheaper total uses another blank, say which one. It is another shirt, not a saving.

## Two suppliers

Call `compare_suppliers` with both names. Give how many products each one wins and the typical difference, then the products where the gap is largest. Do not turn it into one winner when the answer depends on the product.

## A price to charge

Call `get_product_costs` with the price they have in mind. If a sale leaves under about 20%, say so and give the price that would leave 30%.

## Every answer

- Say which country the cost is for and that it covers one item with standard shipping.
- Name any surcharge or paid plan inside the figure.
- Check that the supplier connects to the person's shop before recommending it.
- Keep the links the tools return, so the person can check the price.

## Without the tools

The same figures are public JSON, no key needed: `https://bestprintondemand.co/api/v1/products/unisex-tee/costs?sell_price=25&channel=etsy`. Find a product's name with `https://bestprintondemand.co/api/v1/products?query=hoodie`.
