import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import GridSearchCV
import matplotlib.pyplot as plt

# Read data
data=pd.read_csv("C:/Users/alamia/Desktop/Heart_Disease_Detection/data/cleaned_data.csv")
data.head(3)

# define x&y
X=data[['age', 'sex', 'thalach', 'exang', 'oldpeak', 'ca', 'cp_0',
       'cp_1', 'cp_2', 'slope_1', 'slope_2', 'thal_2', 'thal_3']]
y=data['target']

# split data into train and test
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)

# train model
model=DecisionTreeClassifier()
model.fit(X_train,y_train)

# Define Y predict
y_pred=model.predict(X_test)

# Caluclate Accuracy ,Precision,Recall and F1-score
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1-score:", f1_score(y_test, y_pred))

# Hyperparameter Tuning
param_grid = {
    'max_depth': [3, 5, 7, 10],
    'min_samples_split': [2, 5, 10]
}

# find Best Parameters
grid = GridSearchCV(DecisionTreeClassifier(),param_grid,cv=5,scoring='accuracy')
grid.fit(X_train, y_train)
print("Best Parameters:", grid.best_params_)
best_model = grid.best_estimator_

# caluclate Accuracy after tuning
y_pred = best_model.predict(X_test)
print("Accuracy after tuning:", accuracy_score(y_test, y_pred))

# save model
import joblib
joblib.dump(best_model, "model.joblib")