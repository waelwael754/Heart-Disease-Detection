from rules import *

def run_expert_system():
    print("--- Welcome to the Heart Disease Expert System ---")
    print("Please enter the patient's details below:\n")
    
    # Collect user input
    try:
        p_age = int(input("Age: "))
        p_chol = int(input("Cholesterol level (e.g., 200): "))
        p_trestbps = int(input("Resting Blood Pressure (e.g., 120): "))
        p_thalach = int(input("Maximum Heart Rate Achieved (e.g., 150): "))
        p_bmi = float(input("BMI (e.g., 24.5): "))
        p_smoking = input("Does the patient smoke? (Yes/No): ").strip().title()
        p_exercise = input("Does the patient exercise regularly? (Regular/No): ").strip().title()
        p_exang = int(input("Exercise induced angina? (1 for Yes, 0 for No): "))
        p_fbs = int(input("Fasting blood sugar > 120 mg/dl? (1 for Yes, 0 for No): "))
        
        # Initialize and run the engine
        engine = HeartDiseaseExpert()
        engine.reset()  # Prepares the engine
        
        # Pass the user data into the system as a Fact
        engine.declare(Patient(
            age=p_age,
            chol=p_chol,
            trestbps=p_trestbps,
            thalach=p_thalach,
            bmi=p_bmi,
            smoking=p_smoking,
            exercise=p_exercise,
            exang=p_exang,
            fbs=p_fbs
        ))
        
        print("\n--- Diagnostic Results ---")
        engine.run()  # This triggers the rules based on the inputs provided
        print("--------------------------\n")
        
    except ValueError:
        print("Invalid input detected. Please enter numerical values where requested.")

# This ensures the script runs when you execute the file directly
if __name__ == "__main__":
    run_expert_system()