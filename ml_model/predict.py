import joblib
import pandas as pd

# load model
model = joblib.load("model.joblib")

# sample 
sample = pd.DataFrame([{
    'age':55,
    'sex': 1,
    'cp': 2,
    'thalach': 150,
    'exang': 0,
    'oldpeak': 1.2,
    'slope': 2,
    'ca': 0,
    'thal': 2
}])

# convert to one-hot
sample = pd.get_dummies(sample, columns=['cp', 'slope', 'thal'])

expected_columns = [
    'age','sex', 'thalach', 'exang', 'oldpeak', 'ca',
    'cp_0', 'cp_1', 'cp_2',
    'slope_1', 'slope_2',
    'thal_2', 'thal_3'
]

for col in expected_columns:
    if col not in sample.columns:
        sample[col] = 0

# sort columns
sample = sample[expected_columns]

# prediction
prediction = model.predict(sample)

if prediction[0] == 0:
    print("No Heart Disease")
else:
    print("Heart Disease Detected")