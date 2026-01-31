"""
Generate PurchaseOrders.csv and PurchaseOrderLines.csv.

- Mirrors sales demand patterns with a lag
- Vendor selection weighted by tier (Strategic 55 %, Preferred 30 %, Standard 15 %)
- UnitCost uses cost_inflation (faster than price inflation → margin compression)
- ~12,900 POs total, ~38K lines
"""
import csv
import os
import random
from datetime import date, timedelta
from collections import defaultdict
from config import (
    SEED, DATA_DIR, YEARS, PO_VOLUMES, PO_AVG_VALUES,
    VENDOR_TIERS, COST_INFLATION, SEASONALITY,
    PRODUCT_CATEGORIES, CATEGORY_REVENUE_SHARES,
    CANCEL_RATE,
)

random.seed(SEED + 1)  # offset seed so POs aren't correlated with SOs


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


def _get_warehouse_for_po(year: int, month: int) -> str:
    """POs go to warehouses proportional to their share.
    SAT-01 only receives POs from June 2024 onwards."""
    from config import get_warehouse_weights
    weights = get_warehouse_weights(year, month)
    wh_ids = [k for k, v in weights.items() if v > 0]
    wh_wts = [weights[k] for k in wh_ids]
    return random.choices(wh_ids, weights=wh_wts, k=1)[0]


def run(vendors=None, products=None):
    print("Generating purchase orders...")

    if vendors is None:
        vendors = _load_csv("Vendors.csv")
    if products is None:
        products = _load_csv("Products.csv")
        for p in products:
            p["UnitCost"] = float(p["UnitCost"])
            p["UnitPrice"] = float(p["UnitPrice"])

    # Build vendor selection weights by tier
    vendor_ids = [v["VendorID"] for v in vendors]
    vendor_weights = []
    tier_counts = defaultdict(int)
    for v in vendors:
        tier_counts[v["Tier"]] += 1

    for v in vendors:
        tier = v["Tier"]
        tier_share = VENDOR_TIERS[tier]["purchase_share"]
        vendor_weights.append(tier_share / tier_counts[tier])

    # Group products by category
    products_by_cat = defaultdict(list)
    for p in products:
        products_by_cat[p["Category"]].append(p)
    categories = list(PRODUCT_CATEGORIES.keys())

    all_pos = []
    all_lines = []
    po_counter = 0

    for year in YEARS:
        target_pos = PO_VOLUMES[year]
        target_avg = PO_AVG_VALUES[year]
        cost_mult = COST_INFLATION[year]

        # Category shares for POs roughly mirror sales category shares
        cat_shares = CATEGORY_REVENUE_SHARES[year]
        cat_names = list(cat_shares.keys())
        cat_weights = list(cat_shares.values())

        year_po_total = 0.0
        qty_scalar = 1.0

        for calibration_pass in range(3):
            year_pos = []
            year_lines = []
            year_po_total = 0.0
            line_counter = 0
            pass_po_counter = po_counter

            for month in range(1, 13):
                # PO seasonality mirrors sales but with a 1-month lead
                # (buy before you sell)
                lead_month = month - 1 if month > 1 else 12
                month_pos = int(target_pos / 12 * SEASONALITY[lead_month])

                for _ in range(month_pos):
                    pass_po_counter += 1
                    po_id = f"PO-{year}-{pass_po_counter:05d}"
                    po_date = _random_date_in_month(year, month)
                    vendor_id = random.choices(vendor_ids, weights=vendor_weights, k=1)[0]
                    warehouse_id = _get_warehouse_for_po(year, month)

                    is_cancelled = random.random() < (CANCEL_RATE * 0.5)  # fewer PO cancels

                    # PO lines: 2-5 lines per PO
                    num_lines = random.randint(2, 5)
                    po_total = 0.0
                    chosen_pids = set()

                    for li in range(num_lines):
                        line_counter += 1
                        # Pick category weighted by share
                        cat = random.choices(cat_names, weights=cat_weights, k=1)[0]
                        prods = products_by_cat[cat]
                        prod = random.choice(prods)

                        # Avoid duplicate products within a PO
                        for _ in range(10):
                            if prod["ProductID"] not in chosen_pids:
                                chosen_pids.add(prod["ProductID"])
                                break
                            prod = random.choice(prods)

                        cat_cfg = PRODUCT_CATEGORIES[cat]
                        lo, hi = cat_cfg["qty_range"]
                        # PO quantities are larger than sales line quantities
                        qty = max(1, int(random.triangular(lo * 2, hi * 3, cat_cfg["qty_avg"] * 4) * qty_scalar))
                        unit_cost = round(prod["UnitCost"] * cost_mult, 2)
                        line_total = round(qty * unit_cost, 2)

                        year_lines.append({
                            "LineID": f"POL-{year}-{line_counter:06d}",
                            "POID": po_id,
                            "ProductID": prod["ProductID"],
                            "Quantity": qty,
                            "UnitCost": unit_cost,
                            "LineTotal": line_total,
                        })
                        po_total += line_total

                    status = "Cancelled" if is_cancelled else "Closed"
                    year_pos.append({
                        "POID": po_id,
                        "PODate": po_date.isoformat(),
                        "VendorID": vendor_id,
                        "WarehouseID": warehouse_id,
                        "POTotal": round(po_total, 2),
                        "Status": status,
                    })
                    if not is_cancelled:
                        year_po_total += po_total

            # Calibrate against target
            target_total = target_pos * target_avg
            ratio = year_po_total / target_total if target_total else 1
            if abs(ratio - 1.0) <= 0.05 or calibration_pass == 2:
                print(f"  {year}: PO Total ${year_po_total / 1e6:.1f}M "
                      f"(target ${target_total / 1e6:.1f}M), pass {calibration_pass + 1}")
                break
            qty_scalar *= (1.0 / ratio)

        po_counter += len(year_pos)
        all_pos.extend(year_pos)
        all_lines.extend(year_lines)

    _write_csv("PurchaseOrders.csv", all_pos)
    _write_csv("PurchaseOrderLines.csv", all_lines)
    return {"purchase_orders": all_pos, "purchase_order_lines": all_lines}


if __name__ == "__main__":
    run()
