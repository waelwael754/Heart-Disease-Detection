import collections
import collections.abc
collections.Mapping = collections.abc.Mapping
from experta import *

# Define the Fact class
class Patient(Fact):
    """Information about the patient's health indicators."""
    pass

#  Create the Knowledge Engine
class HeartDiseaseExpert(KnowledgeEngine):
    
    @DefFacts()
    def _initial_action(self):
        print("Starting Heart Disease Risk Assessment...\n")
        yield Patient(action="assess_risk")

    
    ## THE 10 CLINICAL RULES
   

    # Rule 1: PDF Example 1
    @Rule(Patient(chol=P(lambda x: x > 240), age=P(lambda x: x > 50)))
    def rule_1(self):
        print("-> [HIGH RISK] Patient is over 50 with cholesterol > 240.")

    # Rule 2: PDF Example 2
    @Rule(Patient(trestbps=P(lambda x: x > 140), smoking='Yes'))
    def rule_2(self):
        print("-> [HIGH RISK] High blood pressure (>140) combined with smoking.")

    # Rule 3: PDF Example 3
    @Rule(Patient(exercise='Regular', bmi=P(lambda x: x < 25)))
    def rule_3(self):
        print("-> [LOW RISK] Patient exercises regularly and maintains a healthy BMI (<25).")

    # Rule 4: Exercise Angina
    @Rule(Patient(exang=1))
    def rule_4(self):
        print("-> [HIGH RISK] Patient experiences chest pain (angina) during exercise.")

    # Rule 5: Optimal Health
    @Rule(Patient(trestbps=P(lambda x: x <= 120), chol=P(lambda x: x <= 200)))
    def rule_5(self):
        print("-> [LOW RISK] Blood pressure and cholesterol are in optimal ranges.")

    # Rule 6: High Fasting Blood Sugar
    @Rule(Patient(fbs=1, age=P(lambda x: x > 50)))
    def rule_6(self):
        print("-> [MODERATE/HIGH RISK] Elevated fasting blood sugar in a patient over 50.")

    # Rule 7: Young and Healthy Heart Rate
    @Rule(Patient(age=P(lambda x: x < 40), thalach=P(lambda x: x > 150)))
    def rule_7(self):
        print("-> [LOW RISK] Young patient with an excellent maximum heart rate.")

    # Rule 8: Low Max Heart Rate in Seniors
    @Rule(Patient(age=P(lambda x: x > 60), thalach=P(lambda x: x < 110)))
    def rule_8(self):
        print("-> [MODERATE RISK] Senior patient with a low maximum heart rate.")

    # Rule 9: Young Non-Smoker
    @Rule(Patient(age=P(lambda x: x < 30), smoking='No'))
    def rule_9(self):
        print("-> [VERY LOW RISK] Patient is under 30 and does not smoke.")

    # Rule 10: The Critical Danger Zone
    @Rule(Patient(chol=P(lambda x: x > 250), trestbps=P(lambda x: x > 150), age=P(lambda x: x > 60)))
    def rule_10(self):
        print("-> [EXTREME RISK] Critical blood pressure and cholesterol levels in a senior patient.")
    # Rule 11: High oldpeak
    @Rule(Patient(oldpeak=P(lambda x: x > 2)))
    def rule_11(self):
        print("-> [HIGH RISK] Significant ST depression detected.")

    # Rule 12: Many vessels affected
    @Rule(Patient(ca=P(lambda x: x >= 2)))
    def rule_12(self):
        print("-> [HIGH RISK] Multiple vessels affected.")

    # Rule 13: Typical chest pain
    @Rule(Patient(cp=2))
    def rule_13(self):
        print("-> [MODERATE/HIGH RISK] Chest pain type indicates possible disease.")

    # Rule 14: Low max heart rate
    @Rule(Patient(thalach=P(lambda x: x < 120)))
    def rule_14(self):
        print("-> [HIGH RISK] Low maximum heart rate.")

    # Rule 15: Combination rule (strong)
    @Rule(Patient(age=P(lambda x: x > 55), exang=1))
    def rule_15(self):
        print("-> [HIGH RISK] Older patient with exercise angina.")

    # Rule 16: Healthy young case
    @Rule(Patient(age=P(lambda x: x < 45), thalach=P(lambda x: x > 140), exang=0))
    def rule_16(self):
        print("-> [LOW RISK] Young with good heart performance.")

    # Rule 17: Very high cholesterol
    @Rule(Patient(chol=P(lambda x: x > 300)))
    def rule_17(self):
        print("-> [EXTREME RISK] Extremely high cholesterol.")

    # Rule 18: Safe condition
    @Rule(Patient(oldpeak=P(lambda x: x == 0), exang=0))
    def rule_18(self):
        print("-> [LOW RISK] No ST depression and no angina.")