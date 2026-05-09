import streamlit as st
import pandas as pd
import joblib

# Load the saved tree model
model = joblib.load("C:/Users/alamia/Desktop/Heart_Disease_Detection/ml_model/model.joblib")

st.set_page_config(page_title="Heart Health AI", page_icon="❤️")

st.title("🩺 Heart Disease Detection System")
st.write("Using Machine Learning to assess patient risk factors.")

# Sidebar for inputs 
st.sidebar.header("Patient Metrics")
age = st.sidebar.slider("Age", 1, 100, 25)
trestbps = st.sidebar.number_input("Resting Blood Pressure", 80, 200, 120)
chol = st.sidebar.number_input("Cholesterol", 100, 600, 200)
thalach = st.sidebar.number_input("Max Heart Rate", 60, 220, 150)
oldpeak = st.sidebar.slider("ST Depression (Oldpeak)", 0.0, 6.0, 1.0)

# Main UI 
if st.button("Run Diagnostic"):
    # Pre-process input (Scaling it to 0-1 as the model expects)
    # This is a simplified version of your processing logic
    scaled_age = age / 100
    scaled_bps = trestbps / 200
    scaled_chol = chol / 600
    
    # Building the feature vector (matching your X columns)
    features = pd.DataFrame([[scaled_age, scaled_bps, scaled_chol, thalach/200, oldpeak/6]], 
                            columns=['age', 'trestbps', 'chol', 'thalach', 'oldpeak'])
    
    # We add dummy columns for any missing one-hot features
    # (The model needs the exact same number of columns as the training set)
    for col in model.feature_names_in_:
        if col not in features.columns:
            features[col] = 0
            
    # Ensure column order is identical
    features = features[model.feature_names_in_]
    
    prediction = model.predict(features)
    
    st.subheader("Results:")
    if prediction[0] == 1:
        st.error("HIGH RISK DETECTED: Please consult a specialist.")
    else:
        st.success("LOW RISK: Patient metrics appear within normal ranges.")

st.info("Note: This is a student project for Intelligent Programming and not for clinical use.")
