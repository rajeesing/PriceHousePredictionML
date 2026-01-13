from flask import Flask, jsonify, render_template, request
from flask_cors import cross_origin
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

app = Flask(__name__)

# Global variables to hold the model and preprocessors (trained once)
model = None
preprocessor = None
feature_names = None
locations = None  # List of valid locations

# Load and train the model once at startup
def load_and_train_model():
    global model, preprocessor, feature_names, locations

    # Load data
    df = pd.read_csv('multi_house_price.csv')

    # Clean column names (adjust if needed)
    df.columns = df.columns.str.strip()  # Remove any spaces
    df.rename(columns={'bedroom': 'bedrooms'}, inplace=True)  # Standardize name

    # Handle missing values
    df['area'].fillna(df['area'].median(), inplace=True)
    df['bedrooms'].fillna(df['bedrooms'].median(), inplace=True)
    df['age'].fillna(df['age'].median(), inplace=True)

    # Features and target
    X = df[['location', 'area', 'bedrooms', 'age']]
    y = df['price']

    # Preprocessing: OneHot for location, Scale numeric
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), ['area', 'bedrooms', 'age']),
            ('cat', OneHotEncoder(drop='first', sparse_output=False), ['location'])
        ],
        remainder='passthrough'
    )

    # Create pipeline
    pipeline = Pipeline([
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])

    # Fit the model
    pipeline.fit(X, y)

    # Save fitted components
    model = pipeline
    feature_names = (
        pipeline.named_steps['preprocessor']
        .named_transformers_['cat']
        .get_feature_names_out(['location'])
    )
    numeric_features = ['area', 'bedrooms', 'age']
    feature_names = np.concatenate([numeric_features, feature_names])

    # Get list of valid locations
    locations = sorted(df['location'].unique().tolist())

    print("Model trained successfully!")
    print("Valid locations:", locations)

# Train model on app startup
load_and_train_model()

@app.route("/")
def home():
    return render_template('index.html', my_string="Template not found!", my_list=[0, 1, 2, 3, 4, 5])

@app.route("/predict", methods=["POST"])
@cross_origin(origin='*')
def get_prediction():
    param_value = request.get_json(force=True)

    if param_value is None:
        return jsonify({"error": f"{param_value} Missing parameters!"}), 400

    # Get inputs
    try:
        place = param_value.get("location")
        area = param_value.get("area")
        bedrooms = param_value.get("bedrooms")
        age = param_value.get("age")

        if None in (place, area, bedrooms, age):
            return jsonify(error="Missing required parameters"), 400

        if area <= 0 or bedrooms < 0 or age < 0:
            return jsonify(error="Invalid input values (area > 0, bedrooms/age >= 0)"), 400

        if place not in locations:
            return jsonify(error=f"Invalid location. Valid options: {locations}"), 400

    except:
        return jsonify(error="Invalid parameter types"), 400

    # Prepare input data as DataFrame (important for ColumnTransformer)
    input_data = pd.DataFrame([{
        'location': place,
        'area': area,
        'bedrooms': bedrooms,
        'age': age
    }])

    # Predict
    try:
        predicted_price = model.predict(input_data)[0]
        return jsonify(predicted_value=round(predicted_price, 2)), 200
    except Exception as e:
        return jsonify(error="Prediction failed", details=str(e)), 500

if __name__ == '__main__':
    # Better for production: debug=False
    app.run(host='0.0.0.0', port=5000, debug=True)