# 👓 AI-Powered Eyewear Order Management System (OMS)

---

Eluno Eyewear Order Management System (OMS)

An integrated, data-driven order fulfillment engine built with Python and Streamlit to manage the unique lifecycle, prescription routing, and SLA constraints of eyewear orders.
A modular, data-driven fulfillment engine built with Python, Streamlit, and Pandas. This project solves real-world supply chain and shop-floor constraints for eyewear retail, specifically managing prescription routing, automated stock allocation, and predictive SLA breach alerts.

---

## 📌 Project Overview
In retail eyewear operations, delay patterns are deeply tied to lens complexity and laboratory stock levels. If an external vendor has to be engaged for out-of-stock custom prescriptions, turnaround times (TAT) scale unpredictably, leading to missed delivery deadlines.

This system provides an interactive, high-scannability workspace for workshop supervisors to monitor active jobs, automatically calculate fulfillment routes, track service-level agreements (SLAs), and log quality control (QC) failure loops.

---

## 🧠 Core System Modules & How They Work

### 1. Sourcing & Inventory Routing Logic (`inventory.py`)
This backend module serves as the automated stockroom coordinator. Instead of hardcoding static timelines, it calculates custom delivery deadlines dynamically based on two operational parameters:
* **Lens Complexity Base:** Assigns standard processing windows based on manufacturing difficulty (Single Vision = 24h, Bifocal = 48h, Progressive = 72h).
* **Stock Inventory Filter:** It cross-references incoming prescription coordinate pairs `(Sphere, Cylinder)` against an in-house stocking map. If the lens blank is missing from the shelf, the engine triggers a **Procurement Routing Switch**, automatically adding a **48-hour procurement overhead** to the base SLA to account for external supplier lead times.

### 2. Live Operational Tracking Matrix (`app.py` Frontend)
An interactive dashboard optimized for floor managers to eliminate visual clutter and track order lifecycles in real time.
* **Multi-Axis Filters:** Built into the left sidebar, allowing managers to instantly slice and isolate orders by specific retail stores (e.g., Bengaluru vs. Delhi), manufacturing status, or lens configurations.
* **Resilient Data Loading:** Built with specific defensive programming constraints (`dtype={"delay_reason": str}`) to ensure that even if log fields start empty, empty database rows never cause datatype formatting crashes down the line.

### 3. Predictive Telemetry & SLA Alerts (`app.py` Backend Engine)
To prevent operational bottlenecks before they happen, the app runs a deterministic tracking calculation on every active row:
$$\text{Time Remaining} = \text{SLA Hours} - \text{Hours Elapsed}$$
* **Risk Threshold Flags:** If an order uses up more than 85% of its total allowed delivery window, the application intercepts it, flags it as **High Risk**, and surfaces a prominent red warning banner at the top of the interface. This gives supervisors an early warning to prioritize dispatch.

### 4. Quality Control Exception Loop
A key business constraint built into the operational update interface to protect data integrity:
* **Regression Interception:** When a technician handles an order, the system monitors workflow state changes. If an order is pushed *backward* from `Quality Check (QC)` to `Lab Processing` (indicating a lens defect or scratch), the system detects this exception.
* **Audit Trail Enforcement:** It instantly triggers a QC failure warning, forces a clear operational log entry, and locks the delay reason permanently into the persistent data layer.

---

## 📂 Architecture & Data Layer

The project structure is intentionally kept lightweight and clean, separating data, backend business logic, and presentation views:

* **`orders.csv`** (Data Layer): Functions as the persistent database, ensuring all updates, elapsed hours, and audit logs are securely written to disk and saved across system reboots.
* **`inventory.py`** (Business Logic): Houses core procurement logic, stocking dictionary coordinates, and baseline turnaround metrics.
* **`app.py`** (Presentation & State Controller): Controls UI components, sidebar matrices, predictive warning banners, and user update commits.

---

## 🚀 Installation & Local Execution

### 1. Install Dependencies
Run the following command to install the lightweight analytical tools required:
```bash
pip install streamlit pandas
   ```bash
   pip install streamlit pandas
