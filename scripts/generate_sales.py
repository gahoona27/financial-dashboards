"""
Generate SalesOrders.csv and SalesOrderLines.csv.

Key behaviors:
- Month-by-month generation, Jan 2023 - Dec 2025
- Pareto-weighted customer selection (top 10 = ~30 % revenue)
- Date-aware warehouse selection (no SAT-01 before June 2024)
- Year-aware product category shares (HVAC growing, Lighting declining)
- UnitCost column on lines for margin analysis (cost_inflation > price_inflation)
- Calibration loop to hit annual revenue targets within 3 %
"""
import csv
import os
import random
import math
from datetime import date, timedelta
from collections import defaultdict
from config import (
    SEED, DATA_DIR, YEARS, REVENUE_TARGETS, ORDER_VOLUMES,
    AVG_LINES_PER_ORDER, CANCEL_RATE, SEASONALITY,
    COST_INFLATION, PRICE_INFLATION, REVENUE_TOLERANCE,
    CATEGORY_REVENUE_SHARES, PRODUCT_CATEGORIES,
    CUSTOMER_SEGMENTS, TOP_CUSTOMER_REVENUE_SHARE,
    DISCOUNT_DISTRIBUTION, SMALL_DISCOUNT_RANGE, LARGE_DISCOUNT_RANGE,
    get_warehouse_weights, MARGIN_TARGETS,
)

random.seed(SEED)


def _write_csv(filename: str, rows: list[dict]):
    path = os.path.join(DATA_DIR, filename)
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  {filename}: {len(rows)} rows")


def _load_csv(filename: str) -> list[dict]:
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _random_date_in_month(year: int, month: int) -> date:
    start = date(year, month, 1)
    if month == 12:
        end = date(year, 12, 31)
    else:
        end = date(year, month + 1, 1) - timedelta(days=1)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def _build_customer_weights(customers: list[dict]) -> list[float]:
    """Assign Zipf-style weights so top 10 customers get ~30 % of revenue.
    weight(rank_i) = 1 / i^s   where s=0.8 gives ~30 % for top 10 of 280."""
    n = len(customers)
    s = 0.80
    raw = [1.0 / (i + 1) ** s for i in range(n)]
    total = sum(raw)
    return [w / total for w in raw]


def _build_category_line_weights(year: int, products: list[dict]) -> dict:
    """Compute per-product selection weights that yield target category revenue shares.
    Weight = category_revenue_share / (avg_line_value for category) normalized per product."""
    shares = CATEGORY_REVENUE_SHARES[year]
    cat_products: dict[str, list[dict]] = defaultdict(list)
    for p in products:
        cat_products[p["Category"]].append(p)

    product_weights = {}
    for cat, cat_cfg in PRODUCT_CATEGORIES.items():
        share = shares[cat]
        avg_line_val = cat_cfg["qty_avg"] * cat_cfg["avg_unit_price"]
        cat_weight = share / max(avg_line_val, 1)
        prods = cat_products[cat]
        per_product = cat_weight / max(len(prods), 1)
        for p in prods:
            product_weights[p["ProductID"]] = per_product

    # Normalize
    total = sum(product_weights.values())
    for pid in product_weights:
        product_weights[pid] /= total
    return product_weights


def _pick_discount() -> float:
    r = random.random()
    if r < DISCOUNT_DISTRIBUTION["none"]:
        return 0.0
    elif r < DISCOUNT_DISTRIBUTION["none"] + DISCOUNT_DISTRIBUTION["small"]:
        return round(random.uniform(*SMALL_DISCOUNT_RANGE), 3)
    else:
        return round(random.uniform(*LARGE_DISCOUNT_RANGE), 3)


def _pick_quantity(category: str) -> int:
    cfg = PRODUCT_CATEGORIES[category]
    lo, hi = cfg["qty_range"]
    # Use triangular distribution centered near the avg
    qty = int(random.triangular(lo, hi, cfg["qty_avg"]))
    return max(1, qty)


def run(customers=None, products=None):
    print("Generating sales orders...")

    if customers is None:
        customers = _load_csv("Customers.csv")
    if products is None:
        products = _load_csv("Products.csv")
        for p in products:
            p["UnitCost"] = float(p["UnitCost"])
            p["UnitPrice"] = float(p["UnitPrice"])
            p["Weight"] = float(p["Weight"])

    # Sort customers by segment revenue share (descending) for Pareto assignment
    segment_order = sorted(
        CUSTOMER_SEGMENTS.keys(),
        key=lambda s: CUSTOMER_SEGMENTS[s]["revenue_share"],
        reverse=True,
    )
    segment_rank = {s: i for i, s in enumerate(segment_order)}
    customers_sorted = sorted(customers, key=lambda c: (
        segment_rank.get(c["Segment"], 99), c["CustomerID"]
    ))
    customer_weights = _build_customer_weights(customers_sorted)
    customer_ids = [c["CustomerID"] for c in customers_sorted]

    # Product lookup
    product_by_id = {p["ProductID"]: p for p in products}
    product_ids = [p["ProductID"] for p in products]

    all_orders = []
    all_lines = []
    order_counter = 0

    for year in YEARS:
        year_target = REVENUE_TARGETS[year]
        year_margin_target = MARGIN_TARGETS[year]
        cost_mult = COST_INFLATION[year]
        price_mult = PRICE_INFLATION[year]
        target_orders = ORDER_VOLUMES[year]
        avg_lines = AVG_LINES_PER_ORDER[year]

        # Build per-product weights for this year
        prod_weights = _build_category_line_weights(year, products)
        prod_weight_list = [prod_weights.get(pid, 0) for pid in product_ids]

        # Calibration: we may run multiple passes adjusting a quantity scalar
        qty_scalar = 1.0
        best_orders = []
        best_lines = []

        for calibration_pass in range(5):
            year_orders = []
            year_lines = []
            year_revenue = 0.0
            year_cogs = 0.0
            line_counter = 0
            pass_order_counter = order_counter

            for month in range(1, 13):
                month_orders = int(target_orders / 12 * SEASONALITY[month])
                wh_weights = get_warehouse_weights(year, month)
                wh_ids = list(wh_weights.keys())
                wh_wts = list(wh_weights.values())
                # Remove zero-weight warehouses
                active_wh = [(wid, w) for wid, w in zip(wh_ids, wh_wts) if w > 0]
                wh_ids_active = [x[0] for x in active_wh]
                wh_wts_active = [x[1] for x in active_wh]

                for _ in range(month_orders):
                    pass_order_counter += 1
                    order_id = f"SO-{year}-{pass_order_counter:05d}"
                    order_date = _random_date_in_month(year, month)
                    cust_id = random.choices(customer_ids, weights=customer_weights, k=1)[0]
                    wh_id = random.choices(wh_ids_active, weights=wh_wts_active, k=1)[0]

                    # Determine if cancelled
                    is_cancelled = random.random() < CANCEL_RATE

                    # Generate lines
                    num_lines = max(1, int(random.triangular(2, avg_lines * 2, avg_lines)))
                    order_total = 0.0
                    order_lines = []

                    # Pick products for this order (no duplicates within an order)
                    chosen_pids = set()
                    for li in range(num_lines):
                        line_counter += 1
                        # Pick product (avoid duplicates within order)
                        for _ in range(20):
                            pid = random.choices(product_ids, weights=prod_weight_list, k=1)[0]
                            if pid not in chosen_pids:
                                chosen_pids.add(pid)
                                break

                        prod = product_by_id[pid]
                        qty = max(1, int(_pick_quantity(prod["Category"]) * qty_scalar))
                        unit_price = round(prod["UnitPrice"] * price_mult, 2)
                        unit_cost = round(prod["UnitCost"] * cost_mult, 2)
                        discount = _pick_discount()
                        line_total = round(qty * unit_price * (1 - discount), 2)

                        order_lines.append({
                            "LineID": f"SOL-{year}-{line_counter:06d}",
                            "OrderID": order_id,
                            "ProductID": pid,
                            "Quantity": qty,
                            "UnitPrice": unit_price,
                            "UnitCost": unit_cost,
                            "Discount": discount,
                            "LineTotal": line_total,
                        })
                        order_total += line_total
                        if not is_cancelled:
                            year_revenue += line_total
                            year_cogs += qty * unit_cost

                    status = "Cancelled" if is_cancelled else "Closed"
                    year_orders.append({
                        "OrderID": order_id,
                        "OrderDate": order_date.isoformat(),
                        "CustomerID": cust_id,
                        "WarehouseID": wh_id,
                        "OrderTotal": round(order_total, 2),
                        "Status": status,
                    })
                    year_lines.extend(order_lines)

            # Check calibration
            ratio = year_revenue / year_target if year_target else 1
            actual_margin = (year_revenue - year_cogs) / year_revenue if year_revenue else 0

            if abs(ratio - 1.0) <= REVENUE_TOLERANCE:
                best_orders = year_orders
                best_lines = year_lines
                print(f"  {year}: Revenue ${year_revenue / 1e6:.1f}M "
                      f"(target ${year_target / 1e6:.1f}M, ratio {ratio:.3f}), "
                      f"Margin {actual_margin:.1%} (target {year_margin_target:.1%}), "
                      f"pass {calibration_pass + 1}")
                break
            else:
                # Adjust qty_scalar to hit target
                qty_scalar *= (1.0 / ratio)
                best_orders = year_orders
                best_lines = year_lines
                if calibration_pass == 4:
                    print(f"  {year}: Revenue ${year_revenue / 1e6:.1f}M "
                          f"(target ${year_target / 1e6:.1f}M, ratio {ratio:.3f}), "
                          f"Margin {actual_margin:.1%} - USED BEST AFTER 5 PASSES")

        # Commit best results
        order_counter += len(best_orders)
        all_orders.extend(best_orders)
        all_lines.extend(best_lines)

    _write_csv("SalesOrders.csv", all_orders)
    _write_csv("SalesOrderLines.csv", all_lines)
    return {"orders": all_orders, "lines": all_lines}


if __name__ == "__main__":
    run()
