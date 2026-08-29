# order_engine.py

"""
Order Intelligence Engine

Connects:
    orders.csv
        ↓
    Inventory Engine
        ↓
    Dynamic SLA Calculation
        ↓
    SLA Risk Engine
        ↓
    Operational Intelligence

The engine analyzes every order and produces
a single operational intelligence record.
"""

import pandas as pd

from inventory import check_lens_inventory
from sla_engine import calculate_sla_status


# ===============================================================
# CONFIGURATION
# ===============================================================

ORDERS_FILE = "orders.csv"


# ===============================================================
# LOAD ORDERS
# ===============================================================

def load_orders() -> pd.DataFrame:
    """
    Load order data from CSV.

    delay_reason is explicitly loaded as text
    to safely handle empty values.
    """

    return pd.read_csv(
        ORDERS_FILE,
        dtype={
            "delay_reason": str
        }
    )


# ===============================================================
# ANALYZE ONE ORDER
# ===============================================================

def analyze_order(row) -> dict:
    """
    Analyze one order.

    Processing flow:

        Prescription
             ↓
        Inventory Check
             ↓
        Dynamic SLA
             ↓
        SLA Risk
             ↓
        Final Intelligence
    """

    # -----------------------------------------------------------
    # STEP 1: INVENTORY ANALYSIS
    # -----------------------------------------------------------

    inventory_result = check_lens_inventory(
        sphere=row["sphere"],
        cylinder=row["cylinder"],
        lens_type=row["lens_type"],
        coating=row["coating"],
    )

    # -----------------------------------------------------------
    # STEP 2: DYNAMIC SLA
    # -----------------------------------------------------------

    # IMPORTANT:
    # SLA is calculated from inventory + lens complexity.
    #
    # We do NOT trust the sla_hours column in the CSV anymore.

    calculated_sla_hours = (
        inventory_result["total_sla_hours"]
    )

    # -----------------------------------------------------------
    # STEP 3: SLA RISK ANALYSIS
    # -----------------------------------------------------------

    sla_result = calculate_sla_status(
        sla_hours=calculated_sla_hours,
        hours_elapsed=row["hours_elapsed"],
        order_status=row["status"],
    )

    # -----------------------------------------------------------
    # STEP 4: COMBINE ALL INTELLIGENCE
    # -----------------------------------------------------------

    return {

        # -------------------------------------------------------
        # Order information
        # -------------------------------------------------------

        "order_id": row["order_id"],

        "customer_name": row["customer_name"],

        "store_location": row["store_location"],

        "lens_type": row["lens_type"],

        "sphere": row["sphere"],

        "cylinder": row["cylinder"],

        "coating": row["coating"],

        "status": row["status"],

        # -------------------------------------------------------
        # Inventory information
        # -------------------------------------------------------

        "inventory_status": (
            inventory_result["status"]
        ),

        "inventory_available": (
            inventory_result["in_house"]
        ),

        "quantity_available": (
            inventory_result["quantity_available"]
        ),

        "procurement_required": (
            not inventory_result["in_house"]
        ),

        # -------------------------------------------------------
        # SLA information
        # -------------------------------------------------------

        "base_sla_hours": (
            inventory_result["base_sla_hours"]
        ),

        "procurement_hours": (
            inventory_result["procurement_hours"]
        ),

        "calculated_sla_hours": (
            calculated_sla_hours
        ),

        "hours_elapsed": (
            sla_result["hours_elapsed"]
        ),

        "hours_remaining": (
            sla_result["hours_remaining"]
        ),

        "sla_utilization_percent": (
            sla_result["sla_utilization_percent"]
        ),

        # -------------------------------------------------------
        # Risk information
        # -------------------------------------------------------

        "risk_level": (
            sla_result["risk_level"]
        ),

        "recommendation": (
            sla_result["recommendation"]
        ),
    }


# ===============================================================
# ANALYZE ALL ORDERS
# ===============================================================

def analyze_all_orders() -> list:
    """
    Analyze every order in orders.csv.

    Returns:
        List of dictionaries containing
        operational intelligence.
    """

    orders = load_orders()

    results = []

    for _, row in orders.iterrows():

        result = analyze_order(row)

        results.append(result)

    return results


# ===============================================================
# LOCAL TESTING
# ===============================================================

if __name__ == "__main__":

    print("\n========================================")
    print("       ORDER INTELLIGENCE ENGINE")
    print("========================================")

    results = analyze_all_orders()

    for result in results:

        print("\n----------------------------------------")

        print(
            f"Order: {result['order_id']}"
        )

        print(
            f"Customer: "
            f"{result['customer_name']}"
        )

        print(
            f"Lens: "
            f"{result['lens_type']}"
        )

        print(
            f"Prescription: "
            f"{result['sphere']} / "
            f"{result['cylinder']}"
        )

        print(
            f"Status: "
            f"{result['status']}"
        )

        # -------------------------------------------------------
        # Inventory
        # -------------------------------------------------------

        print(
            f"Inventory: "
            f"{result['inventory_status']}"
        )

        print(
            f"Quantity Available: "
            f"{result['quantity_available']}"
        )

        print(
            f"Procurement Required: "
            f"{result['procurement_required']}"
        )

        # -------------------------------------------------------
        # SLA
        # -------------------------------------------------------

        print(
            f"Base SLA: "
            f"{result['base_sla_hours']} hours"
        )

        print(
            f"Procurement Time: "
            f"{result['procurement_hours']} hours"
        )

        print(
            f"Calculated SLA: "
            f"{result['calculated_sla_hours']} hours"
        )

        print(
            f"Hours Elapsed: "
            f"{result['hours_elapsed']} hours"
        )

        print(
            f"Hours Remaining: "
            f"{result['hours_remaining']} hours"
        )

        print(
            f"SLA Utilization: "
            f"{result['sla_utilization_percent']}%"
        )

        # -------------------------------------------------------
        # Risk
        # -------------------------------------------------------

        print(
            f"Risk: "
            f"{result['risk_level']}"
        )

        print(
            f"Recommendation: "
            f"{result['recommendation']}"
        )

    print("\n========================================")
    print("       ANALYSIS COMPLETED")
    print("========================================\n")