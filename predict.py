import pickle
import pandas as pd  # Required to fix the feature name error
import numpy as np

# FIX 1: Ensure the model is loaded and named 'model' globally
try:
    model = pickle.load(open('car_pred_model.pkl', 'rb'))
except Exception as e:
    print(f"Error loading pickle file: {e}")

def get_prediction(data):
    # 1. Extract values from the form
    # Make sure 'present_price' is back in your HTML!
    year = int(data['year'])
    present_price = float(data['present_price'])
    kms_driven = int(data['kms_driven'])
    owner = int(data['owner'])
    
    # Logic for categorical features
    fuel_diesel = 1 if data['fuel_type'] == 'Diesel' else 0
    fuel_petrol = 1 if data['fuel_type'] == 'Petrol' else 0
    seller_individual = 1 if data['seller_type'] == 'Individual' else 0
    transmission_manual = 1 if data['transmission'] == 'Manual' else 0

    # FIX 2: Create a DataFrame with the EXACT names your error message showed
    # Names must match capitalization: 'Year', 'Present_Price', 'Kms_Driven', etc.
    input_df = pd.DataFrame([[
        year, 
        present_price, 
        kms_driven, 
        owner, 
        fuel_diesel, 
        fuel_petrol, 
        seller_individual, 
        transmission_manual
    ]], columns=[
        'Year', 
        'Present_Price', 
        'Kms_Driven', 
        'Owner', 
        'Fuel_Type_Diesel', 
        'Fuel_Type_Petrol', 
        'Seller_Type_Individual', 
        'Transmission_Manual'
    ])

    # 3. Predict using the DataFrame
    prediction = model.predict(input_df)
    return round(prediction[0], 2)