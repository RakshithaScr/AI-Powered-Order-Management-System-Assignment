# app.py

import streamlit as st
import pandas as pd

from order_engine import analyze_all_orders
from ml_engine import train_model, predict_order_risk


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI-Powered Eyewear OMS",
    page_icon="👓",
    layout="wide"
)


# ============================================================
# HEADER
# ============================================================

st.title("👓 AI-Powered Eyewear Order Management System")

st.caption(
    "Intelligent order fulfillment, dynamic SLA monitoring, "
    "inventory routing and ML-based breach prediction"
)

st.markdown("---")


# ============================================================
# LOAD ORDER DATA
# ============================================================

try:

    results = analyze_all_orders()

    orders_df = pd.DataFrame(results)

except Exception as error:

    st.error(
        f"Unable to load order intelligence: {error}"
    )

    st.stop()


# ============================================================
# TRAIN ML MODEL
# ============================================================

try:

    ml_model, _, _ = train_model()

    ml_available = True

except Exception as error:

    ml_available = False

    ml_error = str(error)


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔍 Dashboard Filters")


status_options = [
    "All"
] + sorted(
    orders_df["status"]
    .dropna()
    .unique()
    .tolist()
)


lens_options = [
    "All"
] + sorted(
    orders_df["lens_type"]
    .dropna()
    .unique()
    .tolist()
)


risk_options = [
    "All"
] + sorted(
    orders_df["risk_level"]
    .dropna()
    .unique()
    .tolist()
)


selected_status = st.sidebar.selectbox(
    "Order Status",
    status_options
)


selected_lens = st.sidebar.selectbox(
    "Lens Type",
    lens_options
)


selected_risk = st.sidebar.selectbox(
    "Operational Risk",
    risk_options
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = orders_df.copy()


if selected_status != "All":

    filtered_df = filtered_df[
        filtered_df["status"] == selected_status
    ]


if selected_lens != "All":

    filtered_df = filtered_df[
        filtered_df["lens_type"] == selected_lens
    ]


if selected_risk != "All":

    filtered_df = filtered_df[
        filtered_df["risk_level"] == selected_risk
    ]


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_orders = len(filtered_df)


active_orders = len(
    filtered_df[
        filtered_df["risk_level"] != "COMPLETED"
    ]
)


high_risk = len(
    filtered_df[
        filtered_df["risk_level"] == "HIGH"
    ]
)


breached = len(
    filtered_df[
        filtered_df["risk_level"] == "BREACHED"
    ]
)


procurement = len(
    filtered_df[
        filtered_df["procurement_required"] == True
    ]
)


# ============================================================
# KPI DASHBOARD
# ============================================================

st.subheader("📊 Operational Overview")


col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(
        "Total Orders",
        total_orders
    )


with col2:

    st.metric(
        "Active Orders",
        active_orders
    )


with col3:

    st.metric(
        "🔴 High Risk",
        high_risk
    )


with col4:

    st.metric(
        "🚨 SLA Breached",
        breached
    )


with col5:

    st.metric(
        "📦 Procurement",
        procurement
    )


# ============================================================
# RISK DISTRIBUTION
# ============================================================

st.markdown("---")


left, right = st.columns(2)


with left:

    st.subheader(
        "🚨 SLA Risk Distribution"
    )

    risk_counts = (
        filtered_df["risk_level"]
        .value_counts()
    )

    st.bar_chart(
        risk_counts
    )


with right:

    st.subheader(
        "📦 Order Status Distribution"
    )

    status_counts = (
        filtered_df["status"]
        .value_counts()
    )

    st.bar_chart(
        status_counts
    )


# ============================================================
# ATTENTION CENTER
# ============================================================

st.markdown("---")


st.subheader(
    "⚠️ Orders Requiring Attention"
)


attention_orders = filtered_df[
    filtered_df["risk_level"].isin(
        ["HIGH", "BREACHED"]
    )
]


if len(attention_orders) == 0:

    st.success(
        "✅ No orders currently require immediate attention."
    )

else:

    for _, order in attention_orders.iterrows():

        if order["risk_level"] == "BREACHED":

            st.error(
                f"🚨 **{order['order_id']}** | "
                f"{order['customer_name']} | "
                f"**SLA BREACHED**"
            )

        else:

            st.warning(
                f"⚠️ **{order['order_id']}** | "
                f"{order['customer_name']} | "
                f"**HIGH RISK** | "
                f"{order['hours_remaining']:.1f} "
                f"hours remaining"
            )


# ============================================================
# ORDER TRACKING TABLE
# ============================================================

st.markdown("---")


st.subheader(
    "📋 Order Tracking Board"
)


table_columns = [

    "order_id",

    "customer_name",

    "store_location",

    "lens_type",

    "status",

    "inventory_status",

    "calculated_sla_hours",

    "hours_elapsed",

    "hours_remaining",

    "sla_utilization_percent",

    "risk_level"
]


display_df = filtered_df[
    table_columns
].copy()


display_df = display_df.rename(

    columns={

        "order_id":
            "Order ID",

        "customer_name":
            "Customer",

        "store_location":
            "Store",

        "lens_type":
            "Lens",

        "status":
            "Status",

        "inventory_status":
            "Inventory",

        "calculated_sla_hours":
            "SLA Hours",

        "hours_elapsed":
            "Elapsed",

        "hours_remaining":
            "Remaining",

        "sla_utilization_percent":
            "SLA Used %",

        "risk_level":
            "Risk"
    }
)


st.dataframe(
    display_df,
    hide_index=True,
    use_container_width=True
)


# ============================================================
# ORDER INTELLIGENCE
# ============================================================

st.markdown("---")


st.subheader(
    "🔎 Order Intelligence"
)


if len(filtered_df) > 0:

    selected_order = st.selectbox(

        "Select an order to inspect",

        filtered_df["order_id"].tolist()
    )


    order = filtered_df[
        filtered_df["order_id"]
        == selected_order
    ].iloc[0]


    # --------------------------------------------------------
    # Order details
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown(
            "### 📋 Order"
        )

        st.write(
            f"**Order ID:** {order['order_id']}"
        )

        st.write(
            f"**Customer:** {order['customer_name']}"
        )

        st.write(
            f"**Store:** {order['store_location']}"
        )

        st.write(
            f"**Lens:** {order['lens_type']}"
        )

        st.write(
            f"**Prescription:** "
            f"{order['sphere']} / "
            f"{order['cylinder']}"
        )

        st.write(
            f"**Workflow:** {order['status']}"
        )


    # --------------------------------------------------------
    # SLA
    # --------------------------------------------------------

    with col2:

        st.markdown(
            "### ⏱️ SLA"
        )

        st.write(
            f"**Base SLA:** "
            f"{order['base_sla_hours']} hours"
        )

        st.write(
            f"**Procurement:** "
            f"{order['procurement_hours']} hours"
        )

        st.write(
            f"**Calculated SLA:** "
            f"{order['calculated_sla_hours']} hours"
        )

        st.write(
            f"**Elapsed:** "
            f"{order['hours_elapsed']} hours"
        )

        st.write(
            f"**Remaining:** "
            f"{order['hours_remaining']} hours"
        )

        st.write(
            f"**Utilization:** "
            f"{order['sla_utilization_percent']}%"
        )


    # --------------------------------------------------------
    # Operational intelligence
    # --------------------------------------------------------

    with col3:

        st.markdown(
            "### 🧠 Operational Intelligence"
        )

        st.write(
            f"**Risk:** {order['risk_level']}"
        )

        st.write(
            f"**Inventory:** "
            f"{order['inventory_status']}"
        )

        if order["procurement_required"]:

            st.write(
                "**Procurement:** Required"
            )

        else:

            st.write(
                "**Procurement:** Not Required"
            )

        st.write(
            f"**Recommendation:** "
            f"{order['recommendation']}"
        )


# ============================================================
# MACHINE LEARNING PREDICTION
# ============================================================

st.markdown("---")


st.subheader(
    "🤖 ML SLA Breach Prediction"
)


if not ml_available:

    st.warning(
        "ML prediction is currently unavailable."
    )

    st.caption(
        f"Reason: {ml_error}"
    )

else:

    st.caption(
        "Random Forest model trained on historical "
        "synthetic order data."
    )


    # --------------------------------------------------------
    # Prepare current order for ML model
    # --------------------------------------------------------

    ml_order = {

        "lens_type":
            order["lens_type"],

        "sphere":
            order["sphere"],

        "cylinder":
            order["cylinder"],

        "coating":
            order["coating"]
            if pd.notna(order["coating"])
            else "Unknown",

        "procurement_required":
            order["procurement_required"],

        "quality_failure":
            False,

        "hours_elapsed":
            order["hours_elapsed"],

        "sla_hours":
            order["calculated_sla_hours"],
    }


    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    prediction = predict_order_risk(

        ml_model,

        ml_order
    )


    # --------------------------------------------------------
    # ML metrics
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Breach Probability",
            f"{prediction['breach_probability_percent']}%"
        )


    with col2:

        st.metric(
            "ML Risk",
            prediction["ml_risk_level"]
        )


    with col3:

        if prediction["breach_prediction"]:

            st.metric(
                "Prediction",
                "Likely Breach"
            )

        else:

            st.metric(
                "Prediction",
                "Likely Safe"
            )


    # --------------------------------------------------------
    # ML recommendation
    # --------------------------------------------------------

    if prediction["ml_risk_level"] == "HIGH":

        st.error(
            f"🤖 {prediction['ml_recommendation']}"
        )

    elif prediction["ml_risk_level"] == "MEDIUM":

        st.warning(
            f"🤖 {prediction['ml_recommendation']}"
        )

    else:

        st.success(
            f"🤖 {prediction['ml_recommendation']}"
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")


st.caption(
    "AI-Powered Eyewear OMS | "
    "Operational Intelligence Platform | "
    "Python • Pandas • Streamlit • Scikit-learn"
)
