# AI-Powered Eyewear Order Management System

This project is an AI-powered Order Management System for managing eyewear orders.

I built this project to learn how Python, Machine Learning, and Streamlit can be used together to solve a practical problem.

The system checks orders, verifies lens availability, calculates the SLA, identifies order risks, and uses a Machine Learning model to predict whether an order may breach its SLA.

## What This Project Does

- Tracks eyewear orders
- Checks lens availability
- Calculates SLA based on lens type
- Adds procurement time when a lens is not available
- Identifies low, medium, and high-risk orders
- Detects SLA-breached orders
- Gives recommendations for orders that need attention
- Predicts SLA breach probability using Machine Learning
- Displays everything in a Streamlit dashboard

## Machine Learning

I used a Random Forest Classifier to predict whether an order is likely to breach its SLA.

The model is trained using historical synthetic order data.

The features used by the model include:

- Lens type
- Sphere and cylinder values
- Coating
- Prescription strength
- Lens complexity
- Procurement requirement
- Quality failure
- Hours elapsed
- SLA hours
- SLA utilization

The model provides:

- Breach probability
- Predicted breach result
- ML risk level
- Recommendation

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Random Forest
- CSV

## Project Structure

AI-Eyewear-OMS/
│
├── app.py
├── order_engine.py
├── inventory.py
├── sla_engine.py
├── ml_engine.py
├── orders.csv
├── historical_orders.csv
├── requirements.txt
└── README.md

## Project Flow

Order Data
    ↓
Inventory Check
    ↓
SLA Calculation
    ↓
Risk Analysis
    ↓
ML Prediction
    ↓
Streamlit Dashboard

## How to Run

Clone the repository:

git clone <your-repository-url>

Go to the project folder:

cd AI-Eyewear-OMS

Install the required packages:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run app.py

The application will open in the browser.

## What I Learned

While building this project, I learned about:

- Python application development
- Working with CSV files and Pandas
- Feature engineering
- Machine Learning classification
- Random Forest
- Model evaluation
- Streamlit dashboards
- Connecting multiple Python modules
- Git and GitHub

## Note

The historical order data used for training the Machine Learning model is synthetic and created only for this project.
