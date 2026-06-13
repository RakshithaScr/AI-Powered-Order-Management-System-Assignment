# app.py
import streamlit as st
import pandas as pd
import time
from inventory import check_lens_inventory

# 1. Page Configuration
st.set_page_config(page_title="Eluno Eyewear OMS", layout="wide")
st.title("👓 Eluno AI-Powered Order Management System")
st.markdown("---")

# 2. Helper function to load data safely
def load_orders():
    # Force 'delay_reason' to be treated as text (string) so pandas accepts text updates smoothly
    return pd.read_csv("orders.csv", dtype={"delay_reason": str})

def save_orders(df):
    df.to_csv("orders.csv", index=False)

# Load data into memory
orders_df = load_orders()

# 3. Sidebar Filter Module (As requested in assignment)
st.sidebar.header("🔍 Filter Dashboard")

# Get unique values for dropdowns
all_statuses = ["All"] + list(orders_df["status"].unique())
all_lens_types = ["All"] + list(orders_df["lens_type"].unique())
all_locations = ["All"] + list(orders_df["store_location"].unique())

selected_status = st.sidebar.selectbox("Status", all_statuses)
selected_lens = st.sidebar.selectbox("Lens Type", all_lens_types)
selected_location = st.sidebar.selectbox("Store Location", all_locations)

# Apply filters to data
filtered_df = orders_df.copy()
if selected_status != "All":
    filtered_df = filtered_df[filtered_df["status"] == selected_status]
if selected_lens != "All":
    filtered_df = filtered_df[filtered_df["lens_type"] == selected_lens]
if selected_location != "All":
    filtered_df = filtered_df[filtered_df["store_location"] == selected_location]


# 4. TAT Prediction & Breach Alert Module (Smart Logic)
st.subheader("⚠️ High-Risk SLA Breach Alerts")

breach_alerts = []
for index, row in filtered_df.iterrows():
    # Only check active/non-delivered orders
    if row["status"] != "Delivered":
        time_left = row["sla_hours"] - row["hours_elapsed"]
        
        # Rule: If less than 15% of SLA time remains, or if time left is negative, flag it
        if time_left <= 0:
            breach_alerts.append(f"🚨 **BREACHED:** Order **{row['order_id']}** ({row['customer_name']}) has exceeded its SLA by {abs(time_left)} hours!")
        elif time_left <= (row["sla_hours"] * 0.15):
            breach_alerts.append(f"⚠️ **HIGH RISK:** Order **{row['order_id']}** ({row['customer_name']}) has only {time_left} hours left before breaching!")

# Display alerts if any exist
if breach_alerts:
    for alert in breach_alerts:
        st.error(alert)
    
    # Simulating the automated alert transmission
    st.caption("ℹ️ *System Automation: Automated risk summaries generated and queued for dispatch via communication channels (Email/WhatsApp simulation).*")
else:
    st.success("✅ All filtered active orders are securely within safe SLA operating limits.")


# 5. Order Management Dashboard Table
st.markdown("### 📋 Active Orders Tracking Board")

# Add a calculated column for display clarity
display_df = filtered_df.copy()
display_df["Hours Remaining"] = display_df["sla_hours"] - display_df["hours_elapsed"]

# Display table
st.dataframe(
    display_df[["order_id", "customer_name", "store_location", "lens_type", "status", "sla_hours", "hours_elapsed", "Hours Remaining", "delay_reason"]],
    hide_index=True,
    use_container_width=True
)


# 6. Team Status Update & QC Loop Module
st.markdown("---")
st.markdown("### ⚙️ Operational Controls: Update Order Status")

col1, col2, col3 = st.columns(3)

with col1:
    order_to_update = st.selectbox("Select Order ID", orders_df["order_id"].unique())

with col2:
    new_status = st.selectbox(
        "Target Workflow Stage", 
        ["Order Placed", "Procurement Required", "Lab Processing", "Quality Check (QC)", "Out for Delivery", "Delivered"]
    )

with col3:
    delay_input = st.text_input("Log Reason for Delay/QC Failure (If applicable)", value="")

if st.button("Commit Status Update", type="primary"):
    # Locate row and modify
    idx = orders_df[orders_df["order_id"] == order_to_update].index[0]
    old_status = orders_df.at[idx, "status"]
    
    # Handle the QC Loop scenario requested in assignment
    if old_status == "Quality Check (QC)" and new_status == "Lab Processing":
        st.warning(f"QC Loop Action Triggered: Order {order_to_update} failed Quality Control inspection and has been routed back to Lab Processing.")
        if not delay_input:
            delay_input = "Failed QC Inspection: Routed back to Lab for adjustments."
            
    orders_df.at[idx, "status"] = new_status
    orders_df.at[idx, "delay_reason"] = delay_input if delay_input else "None"
    
    # Save back to CSV
    save_orders(orders_df)
    st.success(f"Order {order_to_update} updated successfully to '{new_status}'!")
    
    # Pause for 2 seconds so the user can easily read the success status message
    time.sleep(2)
    st.rerun()