"""
Generate Shipments.csv.

- One shipment per non-cancelled sales order
- Carrier selection by documented share weights
- FreightCost = carrier avg * freight_inflation * weight_factor * random variance
- On-time / late delivery based on carrier on-time rates
- Freight as % of revenue: 5.6 % / 6.0 % / 6.4 % (Story 2)
"""
import csv
import os
import random
from datetime import date, timedelta
from collections import defaultdict
from config import (
    SEED, DATA_DIR, YEARS, CARRIERS, FREIGHT_INFLATION,
    FREIGHT_PCT_OF_REVENUE, REVENUE_TARGETS, STATE_WEIGHTS,
)

random.seed(SEED + 2)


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


def _pick_destination_state() -> str:
    states = list(STATE_WEIGHTS.keys())
    weights = list(STATE_WEIGHTS.values())
    return random.choices(states, weights=weights, k=1)[0]


def run(orders=None, lines=None):
    print("Generating shipments...")

    if orders is None:
        orders = _load_csv("SalesOrders.csv")
    if lines is None:
        lines = _load_csv("SalesOrderLines.csv")

    # Load products for weight info
    products = _load_csv("Products.csv")
    product_weight = {p["ProductID"]: float(p["Weight"]) for p in products}

    # Build line lookup: order_id -> list of lines
    order_lines = defaultdict(list)
    for line in lines:
        order_lines[line["OrderID"]].append(line)

    # Carrier selection weights
    carrier_ids = [c["id"] for c in CARRIERS]
    carrier_shares = [c["share"] for c in CARRIERS]
    carrier_lookup = {c["id"]: c for c in CARRIERS}

    # Calculate target freight per year
    non_cancelled = [o for o in orders if o["Status"] != "Cancelled"]

    # Group non-cancelled orders by year for freight calibration
    orders_by_year = defaultdict(list)
    for o in non_cancelled:
        yr = int(o["OrderDate"][:4])
        orders_by_year[yr].append(o)

    all_shipments = []
    ship_counter = 0

    for year in YEARS:
        year_orders = orders_by_year.get(year, [])
        if not year_orders:
            continue

        target_freight_pct = FREIGHT_PCT_OF_REVENUE[year]
        target_freight_total = REVENUE_TARGETS[year] * target_freight_pct
        freight_mult = FREIGHT_INFLATION[year]

        # First pass: generate shipments with base freight costs
        year_shipments = []
        year_freight = 0.0

        for o in year_orders:
            ship_counter += 1
            order_date = date.fromisoformat(o["OrderDate"])

            # Pick carrier
            carrier_id = random.choices(carrier_ids, weights=carrier_shares, k=1)[0]
            carrier = carrier_lookup[carrier_id]

            # Calculate total weight from order lines
            o_lines = order_lines.get(o["OrderID"], [])
            total_weight = sum(
                int(l["Quantity"]) * product_weight.get(l["ProductID"], 3.0)
                for l in o_lines
            )
            total_weight = max(10, total_weight)  # minimum 10 lbs

            # Freight cost: base * inflation * weight factor * variance
            weight_factor = max(0.5, min(3.0, total_weight / 200))
            variance = random.uniform(0.75, 1.30)
            freight_cost = round(carrier["avg_cost"] * freight_mult * weight_factor * variance, 2)

            # Ship date: 1-5 days after order date
            ship_date = order_date + timedelta(days=random.randint(1, 5))

            # Promised date: ship_date + 3-10 days
            transit_days = random.randint(3, 10)
            promised_date = ship_date + timedelta(days=transit_days)

            # Actual delivery: on-time or late based on carrier rate
            is_on_time = random.random() < carrier["on_time"]
            if is_on_time:
                delivery_date = promised_date - timedelta(days=random.randint(0, 2))
                delivery_date = max(delivery_date, ship_date + timedelta(days=1))
            else:
                late_days = random.randint(1, 7)
                delivery_date = promised_date + timedelta(days=late_days)

            dest_state = _pick_destination_state()

            year_shipments.append({
                "ShipmentID": f"SH-{year}-{ship_counter:05d}",
                "OrderID": o["OrderID"],
                "CarrierID": carrier_id,
                "WarehouseID": o["WarehouseID"],
                "ShipDate": ship_date.isoformat(),
                "DeliveryDate": delivery_date.isoformat(),
                "PromisedDate": promised_date.isoformat(),
                "FreightCost": freight_cost,
                "TotalWeight": round(total_weight, 1),
                "DestinationState": dest_state,
            })
            year_freight += freight_cost

        # Calibrate freight to hit target percentage
        if year_freight > 0:
            scale = target_freight_total / year_freight
            for s in year_shipments:
                s["FreightCost"] = round(s["FreightCost"] * scale, 2)
            adjusted_total = sum(s["FreightCost"] for s in year_shipments)
            print(f"  {year}: Freight ${adjusted_total / 1e6:.2f}M "
                  f"({adjusted_total / REVENUE_TARGETS[year] * 100:.1f}% of revenue, "
                  f"target {target_freight_pct * 100:.1f}%)")

        all_shipments.extend(year_shipments)

    _write_csv("Shipments.csv", all_shipments)
    return {"shipments": all_shipments}


if __name__ == "__main__":
    run()
