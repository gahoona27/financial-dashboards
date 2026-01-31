"""
Generate InventorySnapshots.csv.

Generates synthetic monthly end-of-month snapshots that hit target metrics:
- Avg inventory value per year
- Declining turnover: 5.5x / 5.1x / 5.0x (Story 5)
- Stockout events: 85 / 110 / 95
- SAT-01 only from June 2024 onwards
"""
import csv
import os
import random
from datetime import date, timedelta
from collections import defaultdict
from config import (
    SEED, DATA_DIR, YEARS,
    INVENTORY_TURNOVER, AVG_INVENTORY_VALUE, COST_INFLATION,
    WAREHOUSES, STOCKOUT_EVENTS, SLOW_MOVING_SKUS,
)

random.seed(SEED + 4)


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


def _end_of_month(year: int, month: int) -> date:
    if month == 12:
        return date(year, 12, 31)
    return date(year, month + 1, 1) - timedelta(days=1)


def run(products=None, **_kwargs):
    print("Generating inventory snapshots...")

    if products is None:
        products = _load_csv("Products.csv")
        for p in products:
            p["UnitCost"] = float(p["UnitCost"])

    product_ids = [p["ProductID"] for p in products]
    product_cost = {p["ProductID"]: float(p["UnitCost"]) for p in products}
    n_products = len(product_ids)

    wh_open_dates = {w["id"]: w["opened"] for w in WAREHOUSES}
    wh_ids = [w["id"] for w in WAREHOUSES]
    # Warehouse capacity shares for inventory distribution
    wh_capacity = {"DAL-01": 0.46, "HOU-01": 0.32, "SAT-01": 0.22}

    all_snapshots = []
    stockout_budget = {y: STOCKOUT_EVENTS[y] for y in YEARS}
    stockout_used = defaultdict(int)

    # Designate slow-moving SKUs (will have very low or zero qty)
    slow_moving_pool = random.sample(product_ids, max(SLOW_MOVING_SKUS.values()))

    for year in YEARS:
        target_avg_value = AVG_INVENTORY_VALUE[year]
        cost_mult = COST_INFLATION[year]
        n_slow = SLOW_MOVING_SKUS[year]
        slow_skus = set(slow_moving_pool[:n_slow])
        target_stockouts = stockout_budget[year]

        for month in range(1, 13):
            snapshot_date = _end_of_month(year, month)
            month_start = date(year, month, 1)

            # Active warehouses this month
            active_wh = [wid for wid in wh_ids if month_start >= wh_open_dates[wid]]
            n_active_wh = len(active_wh)

            # Target total value for this month (slight monthly variance)
            month_var = random.uniform(0.92, 1.08)
            month_target = target_avg_value * month_var

            # Distribute value across warehouses
            total_wh_share = sum(wh_capacity[wid] for wid in active_wh)
            wh_targets = {
                wid: month_target * (wh_capacity[wid] / total_wh_share)
                for wid in active_wh
            }

            # Distribute value across products within each warehouse
            for wh_id in active_wh:
                wh_target = wh_targets[wh_id]
                # Each product gets a share with variance
                per_product_target = wh_target / n_products

                for pid in product_ids:
                    unit_cost = round(product_cost[pid] * cost_mult, 2)

                    if pid in slow_skus:
                        # Slow-moving: very low quantity
                        qty = random.randint(0, 3)
                    elif (stockout_used[year] < target_stockouts
                          and random.random() < target_stockouts / (n_products * 12 * n_active_wh)):
                        # Stockout event
                        qty = 0
                        stockout_used[year] += 1
                    else:
                        # Normal: target value / unit cost with variance
                        prod_var = random.uniform(0.3, 2.0)
                        target_qty = (per_product_target * prod_var) / unit_cost if unit_cost > 0 else 10
                        qty = max(1, int(target_qty))

                    total_value = round(qty * unit_cost, 2)

                    all_snapshots.append({
                        "SnapshotDate": snapshot_date.isoformat(),
                        "ProductID": pid,
                        "WarehouseID": wh_id,
                        "QuantityOnHand": qty,
                        "UnitCost": unit_cost,
                        "TotalValue": total_value,
                    })

        # Report
        year_monthly_values = defaultdict(float)
        for s in all_snapshots:
            if s["SnapshotDate"].startswith(str(year)):
                year_monthly_values[s["SnapshotDate"]] += float(s["TotalValue"])
        avg_monthly = sum(year_monthly_values.values()) / len(year_monthly_values) if year_monthly_values else 0
        print(f"  {year}: Avg monthly inventory ~${avg_monthly / 1e6:.1f}M "
              f"(target ${target_avg_value / 1e6:.1f}M), "
              f"stockouts: {stockout_used[year]} (target {target_stockouts})")

    _write_csv("InventorySnapshots.csv", all_snapshots)
    return {"inventory_snapshots": all_snapshots}


if __name__ == "__main__":
    run()
