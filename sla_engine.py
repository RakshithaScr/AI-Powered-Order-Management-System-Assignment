# sla_engine.py

"""
SLA Monitoring Engine

This module is responsible for:
1. Calculating remaining SLA time
2. Calculating SLA utilization
3. Classifying order risk
4. Handling completed orders
5. Generating operational recommendations
"""


# ---------------------------------------------------------------
# Risk thresholds
# ---------------------------------------------------------------

MEDIUM_RISK_THRESHOLD = 0.70
HIGH_RISK_THRESHOLD = 0.85


# ---------------------------------------------------------------
# SLA calculation
# ---------------------------------------------------------------

def calculate_sla_status(
    sla_hours: float,
    hours_elapsed: float,
    order_status: str = "Order Placed",
) -> dict:
    """
    Calculate the current SLA health of an order.

    Parameters:
        sla_hours:
            Total allowed time for fulfilling the order.

        hours_elapsed:
            Time already consumed by the order.

        order_status:
            Current workflow status of the order.

    Returns:
        Dictionary containing SLA metrics,
        risk level, and recommendation.
    """

    # Convert values to numbers
    sla_hours = float(sla_hours)
    hours_elapsed = float(hours_elapsed)

    # -----------------------------------------------------------
    # Input validation
    # -----------------------------------------------------------

    if sla_hours <= 0:
        raise ValueError(
            "SLA hours must be greater than zero."
        )

    if hours_elapsed < 0:
        raise ValueError(
            "Hours elapsed cannot be negative."
        )

    # -----------------------------------------------------------
    # Completed order
    # -----------------------------------------------------------

    # A delivered order should not continue
    # appearing as an active SLA risk.
    if order_status == "Delivered":

        return {
            "sla_hours": sla_hours,
            "hours_elapsed": hours_elapsed,
            "hours_remaining": 0,
            "sla_utilization": 0,
            "sla_utilization_percent": 0,
            "risk_level": "COMPLETED",
            "recommendation": (
                "Order successfully delivered."
            ),
        }

    # -----------------------------------------------------------
    # Active order calculation
    # -----------------------------------------------------------

    hours_remaining = sla_hours - hours_elapsed

    sla_utilization = hours_elapsed / sla_hours

    sla_utilization_percent = round(
        sla_utilization * 100,
        2,
    )

    # -----------------------------------------------------------
    # Risk classification
    # -----------------------------------------------------------

    if hours_remaining < 0:

        risk_level = "BREACHED"

        recommendation = (
            "Escalate immediately."
        )

    elif sla_utilization >= HIGH_RISK_THRESHOLD:

        risk_level = "HIGH"

        recommendation = (
            "Prioritize this order."
        )

    elif sla_utilization >= MEDIUM_RISK_THRESHOLD:

        risk_level = "MEDIUM"

        recommendation = (
            "Monitor this order closely."
        )

    else:

        risk_level = "LOW"

        recommendation = (
            "Order is within a safe SLA range."
        )

    # -----------------------------------------------------------
    # Return result
    # -----------------------------------------------------------

    return {
        "sla_hours": sla_hours,
        "hours_elapsed": hours_elapsed,
        "hours_remaining": hours_remaining,
        "sla_utilization": sla_utilization,
        "sla_utilization_percent": sla_utilization_percent,
        "risk_level": risk_level,
        "recommendation": recommendation,
    }


# ---------------------------------------------------------------
# Testing
# ---------------------------------------------------------------

if __name__ == "__main__":

    print("\n========================================")
    print("           SLA ENGINE TEST")
    print("========================================")

    # -----------------------------------------------------------
    # Test 1: Low-risk order
    # -----------------------------------------------------------

    print("\nTEST 1: LOW RISK")

    result = calculate_sla_status(
        sla_hours=72,
        hours_elapsed=30,
        order_status="Lab Processing",
    )

    print(result)

    # -----------------------------------------------------------
    # Test 2: High-risk order
    # -----------------------------------------------------------

    print("\nTEST 2: HIGH RISK")

    result = calculate_sla_status(
        sla_hours=72,
        hours_elapsed=65,
        order_status="Lab Processing",
    )

    print(result)

    # -----------------------------------------------------------
    # Test 3: Breached order
    # -----------------------------------------------------------

    print("\nTEST 3: BREACHED")

    result = calculate_sla_status(
        sla_hours=72,
        hours_elapsed=80,
        order_status="Lab Processing",
    )

    print(result)

    # -----------------------------------------------------------
    # Test 4: Delivered order
    # -----------------------------------------------------------

    print("\nTEST 4: DELIVERED")

    result = calculate_sla_status(
        sla_hours=72,
        hours_elapsed=68,
        order_status="Delivered",
    )

    print(result)