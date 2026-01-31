"""
Orchestrator: runs all generators in order, then validation.

Usage:
    cd D:\\Projects\\financial-dashboards\\scripts
    python generate_all.py
"""
import sys
import os
import time

# Ensure the scripts directory is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import DATA_DIR


def main():
    start = time.time()
    os.makedirs(DATA_DIR, exist_ok=True)
    print("=" * 60)
    print("Crestline Distribution Group — Test Data Generator")
    print("=" * 60)

    # ── Step 1: Dimension Tables ──────────────────────────────────────────
    print("\n[1/7] Dimension tables")
    from generate_dimensions import run as gen_dimensions
    dims = gen_dimensions()

    # ── Step 2: Sales Orders + Lines ──────────────────────────────────────
    print("\n[2/7] Sales orders")
    from generate_sales import run as gen_sales
    sales = gen_sales(
        customers=dims["customers"],
        products=dims["products"],
    )

    # ── Step 3: Purchase Orders + Lines ───────────────────────────────────
    print("\n[3/7] Purchase orders")
    from generate_purchases import run as gen_purchases
    purchases = gen_purchases(
        vendors=dims["vendors"],
        products=dims["products"],
    )

    # ── Step 4: Shipments ─────────────────────────────────────────────────
    print("\n[4/7] Shipments")
    from generate_shipments import run as gen_shipments
    shipments = gen_shipments(
        orders=sales["orders"],
        lines=sales["lines"],
    )

    # ── Step 5: Payments ──────────────────────────────────────────────────
    print("\n[5/7] Payments")
    from generate_payments import run as gen_payments
    payments = gen_payments(
        orders=sales["orders"],
        purchase_orders=purchases["purchase_orders"],
        customers=dims["customers"],
        vendors=dims["vendors"],
    )

    # ── Step 6: Inventory Snapshots ───────────────────────────────────────
    print("\n[6/7] Inventory snapshots")
    from generate_inventory import run as gen_inventory
    gen_inventory(products=dims["products"])

    # ── Step 7: Validation ────────────────────────────────────────────────
    print("\n[7/7] Validation")
    from validate_data import run as validate
    ok = validate()

    elapsed = time.time() - start
    print(f"\n{'=' * 60}")
    print(f"Done in {elapsed:.1f}s")
    if ok:
        print("All validation checks PASSED.")
    else:
        print("Some validation checks FAILED — review output above.")
    print(f"Output: {DATA_DIR}")
    print(f"{'=' * 60}")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
