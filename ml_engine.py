# ml_engine.py

"""
SLA BREACH PREDICTION ENGINE
============================

Machine Learning module for predicting whether an eyewear
order is likely to breach its SLA.

Important design decision:
The model does NOT use:
    - hours_remaining
    - the final SLA outcome
    - any feature that directly reveals the target

Instead, it learns from operational characteristics such as:
    - lens complexity
    - prescription complexity
    - procurement requirement
    - coating
    - quality failure
    - current SLA utilization

The historical dataset is synthetic and created for
portfolio/project demonstration purposes.
"""

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)


# ===============================================================
# CONFIGURATION
# ===============================================================

DATA_FILE = "historical_orders.csv"


# ===============================================================
# LOAD DATA
# ===============================================================

def load_training_data():

    df = pd.read_csv(DATA_FILE)

    return df


# ===============================================================
# FEATURE ENGINEERING
# ===============================================================

def engineer_features(df):

    data = df.copy()

    # -----------------------------------------------------------
    # Prescription complexity
    # -----------------------------------------------------------

    data["prescription_strength"] = (
        data["sphere"].abs()
        + data["cylinder"].abs()
    )

    # -----------------------------------------------------------
    # SLA utilization
    #
    # This tells us how much of the SLA has already been used.
    # -----------------------------------------------------------

    data["sla_utilization"] = (
        data["hours_elapsed"]
        / data["sla_hours"]
    )

    # -----------------------------------------------------------
    # Convert boolean values to integers
    # -----------------------------------------------------------

    data["procurement_required"] = (
        data["procurement_required"]
        .astype(int)
    )

    data["quality_failure"] = (
        data["quality_failure"]
        .astype(int)
    )

    # -----------------------------------------------------------
    # Lens complexity score
    # -----------------------------------------------------------

    lens_complexity = {

        "Single Vision": 1,

        "Bifocal": 2,

        "Progressive": 3,
    }

    data["lens_complexity"] = (
        data["lens_type"]
        .map(lens_complexity)
        .fillna(2)
    )

    return data


# ===============================================================
# TRAIN MODEL
# ===============================================================

def train_model():

    df = load_training_data()

    df = engineer_features(df)

    # -----------------------------------------------------------
    # Target
    # -----------------------------------------------------------

    y = df["sla_breached"]

    # -----------------------------------------------------------
    # Features
    #
    # IMPORTANT:
    # We intentionally do NOT use:
    #
    # hours_remaining
    #
    # because it directly reveals the SLA state.
    # -----------------------------------------------------------

    X = df[
        [

            "lens_type",

            "coating",

            "sphere",

            "cylinder",

            "prescription_strength",

            "lens_complexity",

            "procurement_required",

            "quality_failure",

            "hours_elapsed",

            "sla_hours",

            "sla_utilization",
        ]
    ]

    # -----------------------------------------------------------
    # Categorical columns
    # -----------------------------------------------------------

    categorical_features = [

        "lens_type",

        "coating",
    ]

    # -----------------------------------------------------------
    # Numerical columns
    # -----------------------------------------------------------

    numerical_features = [

        "sphere",

        "cylinder",

        "prescription_strength",

        "lens_complexity",

        "procurement_required",

        "quality_failure",

        "hours_elapsed",

        "sla_hours",

        "sla_utilization",
    ]

    # -----------------------------------------------------------
    # Preprocessor
    # -----------------------------------------------------------

    preprocessor = ColumnTransformer(

        transformers=[

            (
                "categorical",

                OneHotEncoder(
                    handle_unknown="ignore"
                ),

                categorical_features,
            ),

            (
                "numerical",

                "passthrough",

                numerical_features,
            ),
        ]
    )

    # -----------------------------------------------------------
    # Random Forest
    # -----------------------------------------------------------

    model = RandomForestClassifier(

        n_estimators=300,

        max_depth=7,

        min_samples_split=5,

        min_samples_leaf=2,

        random_state=42,

        class_weight="balanced",
    )

    # -----------------------------------------------------------
    # Pipeline
    # -----------------------------------------------------------

    pipeline = Pipeline(

        steps=[

            (
                "preprocessor",

                preprocessor,
            ),

            (
                "model",

                model,
            ),
        ]
    )

    # -----------------------------------------------------------
    # Train/Test Split
    # -----------------------------------------------------------

    X_train, X_test, y_train, y_test = (

        train_test_split(

            X,

            y,

            test_size=0.25,

            random_state=42,

            stratify=y,
        )
    )

    # -----------------------------------------------------------
    # Train
    # -----------------------------------------------------------

    pipeline.fit(

        X_train,

        y_train,
    )

    return (

        pipeline,

        X_test,

        y_test,
    )


# ===============================================================
# EVALUATION
# ===============================================================

def evaluate_model(

    pipeline,

    X_test,

    y_test,
):

    predictions = pipeline.predict(

        X_test
    )

    accuracy = accuracy_score(

        y_test,

        predictions,
    )

    precision = precision_score(

        y_test,

        predictions,

        zero_division=0,
    )

    recall = recall_score(

        y_test,

        predictions,

        zero_division=0,
    )

    f1 = f1_score(

        y_test,

        predictions,

        zero_division=0,
    )

    matrix = confusion_matrix(

        y_test,

        predictions,
    )

    print(
        "\n========================================"
    )

    print(
        "       MODEL PERFORMANCE"
    )

    print(
        "========================================"
    )

    print(
        f"\nAccuracy : {accuracy:.2%}"
    )

    print(
        f"Precision: {precision:.2%}"
    )

    print(
        f"Recall   : {recall:.2%}"
    )

    print(
        f"F1 Score : {f1:.2%}"
    )

    print(
        "\nConfusion Matrix:"
    )

    print(matrix)

    print(
        "\nClassification Report:\n"
    )

    print(

        classification_report(

            y_test,

            predictions,

            zero_division=0,
        )
    )

    return {

        "accuracy":
            accuracy,

        "precision":
            precision,

        "recall":
            recall,

        "f1":
            f1,
    }


# ===============================================================
# PREDICT CURRENT ORDER
# ===============================================================

def predict_order_risk(

    pipeline,

    order_data,
):

    data = pd.DataFrame(

        [order_data]
    )

    data = engineer_features(

        data
    )

    X = data[
        [

            "lens_type",

            "coating",

            "sphere",

            "cylinder",

            "prescription_strength",

            "lens_complexity",

            "procurement_required",

            "quality_failure",

            "hours_elapsed",

            "sla_hours",

            "sla_utilization",
        ]
    ]

    # -----------------------------------------------------------
    # Probability
    # -----------------------------------------------------------

    probability = pipeline.predict_proba(

        X
    )[0][1]

    probability_percent = round(

        probability * 100,

        2,
    )

    # -----------------------------------------------------------
    # ML classification
    # -----------------------------------------------------------

    prediction = pipeline.predict(

        X
    )[0]

    # -----------------------------------------------------------
    # Risk interpretation
    # -----------------------------------------------------------

    if probability >= 0.75:

        risk = "HIGH"

        recommendation = (
            "High predicted breach probability. "
            "Prioritize this order."
        )

    elif probability >= 0.45:

        risk = "MEDIUM"

        recommendation = (
            "Moderate predicted breach probability. "
            "Monitor this order closely."
        )

    else:

        risk = "LOW"

        recommendation = (
            "Low predicted breach probability. "
            "Order is currently within a safer range."
        )

    return {

        "breach_prediction":
            bool(prediction),

        "breach_probability":
            probability,

        "breach_probability_percent":
            probability_percent,

        "ml_risk_level":
            risk,

        "ml_recommendation":
            recommendation,
    }


# ===============================================================
# FEATURE IMPORTANCE
# ===============================================================

def show_feature_importance(

    pipeline
):

    preprocessor = pipeline.named_steps[
        "preprocessor"
    ]

    model = pipeline.named_steps[
        "model"
    ]

    # -----------------------------------------------------------
    # Get generated feature names
    # -----------------------------------------------------------

    feature_names = (
        preprocessor
        .get_feature_names_out()
    )

    importances = model.feature_importances_

    importance_df = pd.DataFrame({

        "feature":
            feature_names,

        "importance":
            importances,
    })

    importance_df = (
        importance_df
        .sort_values(
            "importance",
            ascending=False,
        )
        .reset_index(
            drop=True
        )
    )

    print(
        "\n========================================"
    )

    print(
        "       TOP FEATURE IMPORTANCE"
    )

    print(
        "========================================"
    )

    print(
        importance_df.head(10).to_string(
            index=False
        )
    )

    return importance_df


# ===============================================================
# MAIN TEST
# ===============================================================

if __name__ == "__main__":

    print(
        "\n========================================"
    )

    print(
        "       SLA BREACH ML ENGINE"
    )

    print(
        "========================================"
    )

    # -----------------------------------------------------------
    # Train
    # -----------------------------------------------------------

    model, X_test, y_test = train_model()

    # -----------------------------------------------------------
    # Evaluate
    # -----------------------------------------------------------

    evaluate_model(

        model,

        X_test,

        y_test,
    )

    # -----------------------------------------------------------
    # Feature importance
    # -----------------------------------------------------------

    show_feature_importance(

        model
    )

    # -----------------------------------------------------------
    # Test order
    # -----------------------------------------------------------

    print(
        "\n========================================"
    )

    print(
        "       SAMPLE ORDER PREDICTION"
    )

    print(
        "========================================"
    )

    sample_order = {

        "lens_type":
            "Bifocal",

        "sphere":
            -1.00,

        "cylinder":
            -0.50,

        "coating":
            "Anti-Glare",

        "procurement_required":
            False,

        "quality_failure":
            True,

        "hours_elapsed":
            46.0,

        "sla_hours":
            48.0,
    }

    prediction = predict_order_risk(

        model,

        sample_order,
    )

    print(
        f"\nML Breach Prediction: "
        f"{prediction['breach_prediction']}"
    )

    print(
        f"ML Breach Probability: "
        f"{prediction['breach_probability_percent']}%"
    )

    print(
        f"ML Risk Level: "
        f"{prediction['ml_risk_level']}"
    )

    print(
        f"Recommendation: "
        f"{prediction['ml_recommendation']}"
    )

    print(
        "\n========================================"
    )

    print(
        "       ML TEST COMPLETED"
    )

    print(
        "========================================\n"
    )
