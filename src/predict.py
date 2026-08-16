import os
import pandas as pd
import joblib

# Get project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load trained model
model_path = os.path.join(project_root, "models", "car_price_model.pkl")
model = joblib.load(model_path)

# New car details
new_car = pd.DataFrame({
    "Year": [2018],
    "Present_Price": [9.5],
    "Driven_kms": [30000],
    "Fuel_Type": ["Petrol"],
    "Selling_type": ["Dealer"],
    "Transmission": ["Manual"],
    "Owner": [0]
})

# Predict selling price
predicted_price = model.predict(new_car)[0]

print(f"Predicted Selling Price: ₹{predicted_price:.2f} lakh")