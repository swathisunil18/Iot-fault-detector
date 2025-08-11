import joblib
import numpy as np

model = joblib.load("iot_model.pkl")

vo = float(input("Enter the Voltage: "))
cu = float(input("Enter the Current : "))
tem = float(input("Enter the Temperature : "))     
vib = float(input("Enter the Vibration : "))

res = model.predict(np.array([[vo, cu, tem, vib]]))

if res[0]==0:
    print("No Fault")
else:
    print("Fault")