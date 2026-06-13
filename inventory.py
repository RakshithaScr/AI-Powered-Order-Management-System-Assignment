# inventory.py

# A simple dictionary acting as our in-house inventory database
# Key: (Sphere, Cylinder), Value: Quantity available in stock
IN_HOUSE_LENS_STOCK = {
    # Format: (Sphere, Cylinder)
    (0.00, 0.00): 10,   # Plano/Zero Power
    (-0.50, 0.00): 5,
    (-1.00, -0.50): 4,
    (-2.00, 0.00): 8,
    (+1.00, 0.00): 3,
    (+1.50, -0.25): 2
}

def check_lens_inventory(sphere, cylinder, lens_type, coating):
    """
    Checks if the requested prescription and lens configuration is in stock.
    Returns a dictionary with availability status and estimated base processing time.
    """
    # Convert inputs to float to match our inventory keys
    sph = float(sphere)
    cyl = float(cylinder)
    
    # 1. Determine SLA based on Lens Type
    if lens_type == "Single Vision":
        base_sla_hours = 24  # Fast processing
    elif lens_type == "Bifocal":
        base_sla_hours = 48
    elif lens_type == "Progressive":
        base_sla_hours = 72  # Complex lenses take longer
    else:
        base_sla_hours = 48

    # 2. Check if the prescription power is physically in the lab
    prescription_key = (sph, cyl)
    
    if prescription_key in IN_HOUSE_LENS_STOCK and IN_HOUSE_LENS_STOCK[prescription_key] > 0:
        # Power is in-house! It can be processed immediately.
        return {
            "in_house": True,
            "status": "Ready for Lab Processing",
            "sla_hours": base_sla_hours,
            "message": "Lens power available in-house. Order fast-tracked."
        }
    else:
        # Power is out of stock / special order. Adds procurement delay.
        additional_procurement_hours = 48 
        total_sla = base_sla_hours + additional_procurement_hours
        return {
            "in_house": False,
            "status": "Procurement Required",
            "sla_hours": total_sla,
            "message": f"Lens power out-of-stock. Sourcing adds {additional_procurement_hours} hours to SLA."
        }

# This lets us test our logic right inside this file to make sure it works!
if __name__ == "__main__":
    print("--- Testing Inventory Logic ---")
    # Test an in-stock item
    print(check_lens_inventory(0.00, 0.00, "Single Vision", "Anti-Glare"))
    # Test an out-of-stock item
    print(check_lens_inventory(-5.00, -2.00, "Progressive", "Blue Cut"))