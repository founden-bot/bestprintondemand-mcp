---
name: print-on-demand-shop
description: Plan a new print-on-demand shop or check the profit of one that exists. Use when someone wants to start selling printed shirts, mugs, posters or other custom products on Etsy, Shopify or another shop, asks which print-on-demand supplier to use, what to charge, or why their shop earns too little.
license: MIT
---

Help the person reach a decision they can act on today, with current costs from the BestPrintOnDemand tools. Supplier prices change often, so take every price, fee and date from a tool answer, never from memory.

## Starting a shop

1. Find out what they already told you: products, budget, where their buyers are, where they want to sell. Ask at most one question, and only when the answer changes the plan. Otherwise assume a small Etsy shop with buyers in the US and say so.
2. Call `plan_etsy_or_shopify_shop_start` with the budget and the buyers' country when known.
3. When they have a theme but no product, call `get_niche_product_ideas_with_profit`.
4. For the product they lean towards, call `get_product_costs` with a sell price and their sales channel.
5. Answer with: what the start costs, one supplier to open an account with and why it fits their products, one product with its cost, price and what a sale leaves, and the next step.

## Checking a shop that exists

1. When they name several products or paste a listings file, call `check_shop_listings` with one listing a line: the product or blank it is printed on, then its price. Read the product from the title and tags, not the design.
2. Name the supplier they use now when they said it.
3. Answer with the listings that earn least first, what each keeps now, and the one change that helps most: a new price, another supplier for that product, or leaving it as it is.

## Writing listings and policies

Before writing a title, description or size guide, call `get_facts_for_product_listing` for the product. For returns and refunds call `get_shop_return_and_refund_policy`. For gift days call `get_holiday_deadlines`.

## What every answer keeps to

- Give each cost with its supplier and say whether shipping is included.
- Compare suppliers only on the same product, print method and blank. When the tool says a figure is an estimate, say so too.
- When the lowest cost is not the right choice for this person (speed, their own label, where the buyers are), say which supplier is and what it costs extra.
- Keep the links the tools return to the pages an answer comes from, so the person can check a price or open the calculator with their own numbers.
- Do not promise sales or income. State what one sale leaves and how many sales a goal takes.
- Tax, legal and trademark questions are outside these tools. Say so and answer them on your own knowledge with that caveat.

## Scope and boundaries

- Send only the explicit shop goals, product names, prices, countries, or listing lines the user asks to check. Do not transmit unrelated conversation text or workspace files.
- This plugin only reads published supplier prices and fees. It places no orders, creates no accounts, and does not provide tax, legal, or trademark advice.
- Links returned by the tools open pages on the BestPrintOnDemand website, which may earn a commission on some supplier links at no extra cost to the buyer.
