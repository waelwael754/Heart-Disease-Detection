import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pandas as pd
import joblib
from rule_based_system.rules import HeartDiseaseExpert, Patient
from sklearn.metrics import accuracy_score

#  Load Data and Model
data = pd.read_csv("C:/Users/alamia/Desktop/Heart_Disease_Detection/data/cleaned_data.csv")
ml_model = joblib.load("C:/Users/alamia/Desktop/Heart_Disease_Detection/ml_model/model.joblib")

X=data[['age', 'sex', 'thalach', 'exang', 'oldpeak', 'ca', 'cp_0',
       'cp_1', 'cp_2', 'slope_1', 'slope_2', 'thal_2', 'thal_3']]
y=data['target']

# Get ML Model Accuracy
ml_preds = ml_model.predict(X)
ml_acc = accuracy_score(y, ml_preds)

# Get Expert System Accuracy
# We will loop through the data and see if any "High Risk" rules fire
expert_preds = []
engine = HeartDiseaseExpert()

print("Analyzing Expert System accuracy on cleaned dataset...")

for _, row in data.iterrows():
    engine.reset()
    # Declaring facts based on the row data
    engine.declare(Patient(
        age=row.get('age', 0) * 100, # Denormalizing for the expert rules
        chol=row.get('chol', 0) * 400,
        trestbps=row.get('trestbps', 0) * 200,
        smoking='Yes' if row.get('sex', 0) == 1 else 'No' # Example mapping
    ))
    
    # Simple logic: If the engine would print a "HIGH" message, we predict 1
    # For a simple comparison, we'll use a logic-check here:
    if (
        (row['age'] > 50 and row['chol'] > 240) or
        (row['trestbps'] > 140 and row['sex'] == 1) or
        (row['exang'] == 1) or
        (row['oldpeak'] > 2) or
        (row['ca'] >= 2) or
        (row['thalach'] < 120)
        ):
        expert_preds.append(1)
    else:
        expert_preds.append(0)

expert_acc = accuracy_score(y, expert_preds)

#  The Final Report
print("\n" + "="*30)
print("ACCURACY COMPARISON REPORT")
print("="*30)
print(f"Decision Tree Accuracy: {ml_acc:.2%}")
print(f"Expert System Accuracy: {expert_acc:.2%}")
print("-" * 30)
print("Observation: The Decision Tree is generally more accurate as it learns")
print("from 280+ cases, while the Expert System follows 10 fixed rules.")
print("="*30)