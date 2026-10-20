# ML- Based Eyewear Order Management System

This project is an Machine Learning Based Eyewear Order Management System for managing eyewear orders.

I built this project to learn how Python, Machine Learning, and Streamlit can be used together to solve a practical problem.

The system checks orders, verifies lens availability, calculates the SLA, identifies order risks, and uses a Machine Learning model to predict whether an order may breach its SLA.

## Features

- Tracks eyewear orders
- Checks lens availability
- Calculates SLA based on lens type
- Adds procurement time when a lens is not available
- Identifies low, medium, and high-risk orders
- Detects SLA-breached orders
- Provides recommendations for orders that need attention
- Predicts SLA breach probability using Machine Learning
- Displays order information and ML predictions through a Streamlit dashboard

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

The model provides the breach probability, predicted result, risk level, and recommendation.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Random Forest
- CSV

## Project Structure

- app.py - Streamlit dashboard
- order_engine.py - Handles order analysis
- inventory.py - Checks lens inventory and procurement
- sla_engine.py - Calculates SLA and order risk
- ml_engine.py - Trains and runs the ML model
- orders.csv - Current order data
- historical_orders.csv - Historical data used for ML training
- requirements.txt - Required Python packages

## How to Run

Clone the repository:

    git clone <your-repository-url>

Go to the project folder:

    cd AI-Eyewear-OMS

Install the required packages:

    pip install -r requirements.txt

Run the application:

    streamlit run app.py

## What I Learned

While building this project, I learned about:

- Python application development
- Pandas and data processing
- Feature engineering
- Machine Learning classification
- Random Forest
- Model evaluation
- Streamlit
- Connecting multiple Python modules
- Git and GitHub

## Note

The historical order data used for training the Machine Learning model is synthetic and created only for this project.
