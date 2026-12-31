"""Price one US listing by size and compare a test print with repeat orders.

Run beside compare_pod_costs.py. No API key, account or third-party packages.
Only the style, sizes, selling price and shop type go to BestPrintOnDemand.
"""

import argparse
from decimal import Decimal
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from compare_pod_costs import call_tool

STYLES = {
    "3001": ("unisex-tee", "Bella+Canvas 3001"),
    "1717": ("heavyweight-tee", "Comfort Colors 1717"),
    "18500": ("pullover-hoodie", "Gildan 18500"),
    "18000": ("crewneck-sweatshirt", "Gildan 18000"),
}
SHOPS = {"etsy": "Etsy", "shopify-own": "Shopify (own store)", "tiktok-shop": "TikTok Shop"}
PRINTERS = {"Printful", "Printify", "Gelato"}
SIZES = ["S", "M", "L", "XL", "2XL", "3XL", "4XL", "5XL"]


def read(tool, **params):
    response = call_tool(tool, params).get("result", {})
    if response.get("isError") or "structuredContent" not in response:
        raise ValueError(f"No verified result for {tool}. Check your inputs and try again.")
    return response["structuredContent"]


def check_page(url, page, label):
    parts = urlsplit(url)
    if (parts.scheme, parts.netloc, parts.path) != ("https", "bestprintondemand.co", page):
        raise ValueError("Unexpected comparison page")
    query = dict(parse_qsl(parts.query))
    query.update(utm_source="github", utm_medium="mcp-example",
                 utm_campaign="jan27-first-print", utm_content=label)
    return urlunsplit(parts._replace(query=urlencode(query)))


def prices(product, blank, shop, price, size):
    result = read("get_product_costs", product=product, garment_size=size,
                  sell_price=float(price), channel=shop, buyer_pays_shipping=False)
    scenario, item = result["scenario"], result["product"]
    if (item.get("blank") != blank or scenario["channel"] != SHOPS[shop]
            or scenario["shippingPaidBy"] != "seller" or Decimal(str(scenario["sellPriceUsd"])) != price):
        raise ValueError("The quote did not match your listing.")
    lines = []
    for row in result["offers"]:
        if (row["supplier"] not in PRINTERS or row["blank"] != blank
                or row.get("printMethod") != "DTG" or row["size"] != size or row["frontAndBack"]
                or row["region"] != "US" or row["shippingEstimated"]):
            continue
        cost = Decimal(str(row["totalUsd"]))
        fee = Decimal(str(row["profit"]["channelFeeUsd"]))
        net = Decimal(str(row["profit"]["profitUsd"]))
        if net != price - cost - fee:
            raise ValueError("The price, costs and fees do not balance.")
        lines.append((cost, row["supplier"], fee, net, row["quotePage"]))
    if not lines:
        return [f"{size}   No comparable price for this size."]
    lines.sort()
    report = [f"{size}   Based on size differences checked {result['garmentOption']['checked']}"]
    for cost, name, fee, net, url in lines:
        report.append(f"  {name:9}  {cost:7.2f} delivered  {fee:6.2f} fees  {net:7.2f} left")
    if lines[0][3] <= 0:
        report.append("  Even the cheapest quoted option leaves nothing or loses money.")
    report.append("  " + check_page(lines[0][4], "/products/" + product, "price-" + size.lower()))
    return report


def samples(product, blank):
    result = read("plan_pod_sample_order", sku=product, country="US", quantity=1,
                  size="L", color="Black", store_open=False, front_and_back=False)
    plan = result["preLaunchComparison"]
    if (plan["blank"], plan["color"], plan["size"], plan["sides"]) != (blank, "Black", "L", "front"):
        raise ValueError("The sample model or variant changed.")
    lines = ["", "Sample check only | Black L, US front print, one order",
             "Gelato's first sample discount lasts 48 hours after signup.",
             "Printful's starts the month after connecting a shop.",
             "Printify Choice can route repeat orders to a different printer."]
    for row in plan["options"]:
        if row["supplier"] not in PRINTERS or row["blank"] != blank or row["method"] != "DTG":
            continue
        lines.append(f"  {row['supplier']} ({row['fulfillment']})")
        lines.append(f"    Before opening: {row['preLaunchUsd']:.2f}   Regular: {row['regularUsd']:.2f}")
    lines.append("  " + check_page(plan["samplePlannerUrl"], "/print-on-demand-samples", "sample"))
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--style", choices=STYLES, default="3001")
    parser.add_argument("--shop", choices=SHOPS, default="etsy")
    parser.add_argument("--price", type=Decimal, default=Decimal("25"))
    parser.add_argument("--sizes", nargs="+", choices=SIZES, default=["L", "4XL"])
    args = parser.parse_args()
    p = args.price
    if not p.is_finite() or not (0 < p <= 10000) or p != p.quantize(Decimal(".01")):
        parser.error("Use a positive dollar price up to 10000 with at most two decimal places.")
    product, blank = STYLES[args.style]
    lines = [f"{blank} | {SHOPS[args.shop]} | USD {p:.2f} | One front print, seller pays US shipping",
             "Size estimates exclude tax, ads, refunds, plan fees and creator commissions.",
             "Check your exact color before publishing. Prices can vary by printer."]
    for size in dict.fromkeys(args.sizes):
        lines.extend(prices(product, blank, args.shop, p, size))
    lines.extend(samples(product, blank))
    lines.extend(["", "Data from BestPrintOnDemand (CC BY 4.0).",
                  "Some of the links on BestPrintOnDemand are from our partners. We might earn a commission if you click one."])
    print("\n".join(lines))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise SystemExit(f"Could not verify the full comparison. {exc}") from None
