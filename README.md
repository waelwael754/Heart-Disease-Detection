# Heart Disease Detection Project

##  Description
This project predicts heart disease using:
- Machine Learning (Decision Tree)
- Rule-Based Expert System

##  Models Used
- Decision Tree Classifier
- Expert System using Experta

##  Project Structure
- ml_model/ → model training & prediction
- rule_based_system/ → expert system rules
- utils/ → data processing
- reports/ → accuracy comparison

##  How to Run

### 1. Train Model
python ml_model/train_model.py

### 2. Predict
python ml_model/predict.py

### 3. Expert System
python rule_based_system/expert_system.py

### 4. Accuracy Comparison
python reports/accuracy_comparison.py

### 5. Run App (Streamlit)
streamlit run app.py

##  Results
- Decision Tree Accuracy: 86.93%
- Expert System Accuracy: 55.83%

##  Conclusion
Machine learning provides higher accuracy, while expert systems offer explainability.