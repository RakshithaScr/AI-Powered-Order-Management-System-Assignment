# 👓 Eluno Eyewear Order Management System (OMS)

An integrated, data-driven order fulfillment engine built with Python and Streamlit to manage the unique lifecycle, prescription routing, and SLA constraints of eyewear orders.

---

## 🏗️ 1-Page Architecture & System Note

### 1. Core Modules & Workflow Logic
* **Module 1: Lens Inventory Routing:** The system reads incoming prescription pairs `(Sphere, Cylinder)`. If the power is available in the local database (`IN_HOUSE_LENS_STOCK`), the order is fast-tracked. If out-of-stock, the backend dynamically appends a 48-hour procurement window to the base lens SLA (Single Vision: 24h, Bifocal: 48h, Progressive: 72h).
* **Module 2: Interactive Team Dashboard:** Built using **Streamlit** and **Pandas** for high-scannability tracking. It provides live filtering by store location, lens type, and operational status. 
* **Module 3: Quality Control (QC) Feedback Loop:** If a technician updates an order from `Quality Check (QC)` back to `Lab Processing`, the application detects the exception, forces a regression loop, and requires a delay reason log to protect order integrity.

### 2. Predictive TAT & Automation Engine
* **SLA Breach Forecasting:** The system runs a high-efficiency deterministic algorithm tracking $\text{SLA Hours} - \text{Hours Elapsed}$. 
* **Predictive Telemetry Alerts:** If an active order has less than 15% of its total SLA remaining, the system raises a **High Breach Risk** alert on the board and creates a simulated broadcast payload intended for automated Email/WhatsApp dispatch.

---

## 🚀 How to Run the Application

1. **Install Dependencies:**
   ```bash
   pip install streamlit pandas