# predict.py

import pickle
import numpy as np

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

print("✅ Model loaded successfully")

# Take user input
print("\nEnter the following details:")

preg = int(input("Pregnancies: "))
glu = int(input("Glucose: "))
bp = int(input("Blood Pressure: "))
skin = int(input("Skin Thickness: "))
insulin = int(input("Insulin: "))
bmi = float(input("BMI: "))
dpf = float(input("Diabetes Pedigree Function: "))
age = int(input("Age: "))

# Convert to array
data = np.array([[preg, glu, bp, skin, insulin, bmi, dpf, age]])

# Prediction
result = model.predict(data)

if result[0] == 1:
    print("\n⚠️ Person is likely Diabetic")
else:
    print("\n✅ Person is Not Diabetic")