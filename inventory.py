# inventory.py

"""
Inventory and Fulfillment Routing Engine

Responsibilities:
- Check lens prescription availability
- Determine SLA from lens complexity
- Add procurement time when stock is unavailable
- Return the recommended fulfillment route
"""


# ===============================================================
# IN-HOUSE LENS INVENTORY
# ===============================================================

IN_HOUSE_LENS_STOCK = {
    # (Sphere, Cylinder): Quantity

    (0.00, 0.00): 10,
    (-0.50, 0.00): 5,
    (-1.00, -0.50): 4,
    (-2.00, 0.00): 8,
    (1.00, 0.00): 3,
    (1.50, -0.25): 2,
}


# ===============================================================
# SLA CONFIGURATION
# ===============================================================

LENS_BASE_SLA = {
    "Single Vision": 24,
    "Bifocal": 48,
    "Progressive": 72,
}

PROCUREMENT_HOURS = 48


# ===============================================================
# INVENTORY CHECK
# ===============================================================

def check_lens_inventory(
    sphere,
    cylinder,
    lens_type,
    coating=None,
):
    """
    Check whether the requested prescription
    is available in-house.

    Returns:
        Dictionary containing inventory,
        fulfillment and SLA information.
    """

    # -----------------------------------------------------------
    # Convert prescription values
    # -----------------------------------------------------------

    sph = float(sphere)
    cyl = float(cylinder)

    prescription_key = (sph, cyl)

    # -----------------------------------------------------------
    # Determine base SLA
    # -----------------------------------------------------------

    base_sla_hours = LENS_BASE_SLA.get(
        lens_type,
        48,
    )

    # -----------------------------------------------------------
    # Check inventory
    # -----------------------------------------------------------

    quantity_available = IN_HOUSE_LENS_STOCK.get(
        prescription_key,
        0,
    )

    in_house = quantity_available > 0

    # -----------------------------------------------------------
    # In-stock route
    # -----------------------------------------------------------

    if in_house:

        procurement_hours = 0

        total_sla_hours = base_sla_hours

        fulfillment_status = (
            "Ready for Lab Processing"
        )

        message = (
            "Lens power available in-house. "
            "Order can proceed to lab processing."
        )

    # -----------------------------------------------------------
    # Procurement route
    # -----------------------------------------------------------

    else:

        procurement_hours = PROCUREMENT_HOURS

        total_sla_hours = (
            base_sla_hours
            + procurement_hours
        )

        fulfillment_status = (
            "Procurement Required"
        )

        message = (
            f"Lens power unavailable. "
            f"External procurement adds "
            f"{PROCUREMENT_HOURS} hours."
        )

    # -----------------------------------------------------------
    # Return result
    # -----------------------------------------------------------

    return {
        "in_house": in_house,
        "quantity_available": quantity_available,
        "status": fulfillment_status,
        "base_sla_hours": base_sla_hours,
        "procurement_hours": procurement_hours,
        "total_sla_hours": total_sla_hours,
        "message": message,
    }


# ===============================================================
# LOCAL TESTING
# ===============================================================

if __name__ == "__main__":

    print("\n========================================")
    print("       INVENTORY ENGINE TEST")
    print("========================================")

    # -----------------------------------------------------------
    # TEST 1: IN-STOCK
    # -----------------------------------------------------------

    print("\nTEST 1: IN-STOCK")

    result = check_lens_inventory(
        sphere=0.00,
        cylinder=0.00,
        lens_type="Single Vision",
        coating="Anti-Glare",
    )

    print(result)

    # -----------------------------------------------------------
    # TEST 2: OUT-OF-STOCK
    # -----------------------------------------------------------

    print("\nTEST 2: OUT-OF-STOCK")

    result = check_lens_inventory(
        sphere=-5.00,
        cylinder=-2.00,
        lens_type="Progressive",
        coating="Blue Cut",
    )

    print(result)

    # -----------------------------------------------------------
    # TEST 3: PROGRESSIVE IN-STOCK
    # -----------------------------------------------------------

    print("\nTEST 3: PROGRESSIVE IN-STOCK")

    result = check_lens_inventory(
        sphere=1.50,
        cylinder=-0.25,
        lens_type="Progressive",
        coating="Crizal",
    )

    print(result)