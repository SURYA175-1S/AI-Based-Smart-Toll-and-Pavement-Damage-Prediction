import tkinter as tk
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# Load data
data = pd.read_csv("road_data.csv")

X = data[['weight','pressure','stress','axles','speed']]
y = data['toll']

# Split data
X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X_train,y_train)

# Accuracy
pred = model.predict(X_test)
acc = r2_score(y_test,pred)

def predict():
    w=float(weight.get())
    p=float(pressure.get())
    s=float(stress.get())
    a=float(axles.get())
    sp=float(speed.get())

    toll=model.predict([[w,p,s,a,sp]])[0]
    damage=(w+p+s)/200

    output.config(
        text=f"Toll = ₹{int(toll)}\nDamage = {damage:.1f}%"
    )

root=tk.Tk()
root.title("Smart Toll Prediction")
root.geometry("420x550")
root.config(bg="lightblue")

tk.Label(root,text="SMART TOLL SYSTEM",
font=("Arial",18,"bold"),
bg="lightblue").pack(pady=10)

tk.Label(root,text=f"Model Accuracy (R²): {acc*100:.2f}%",
font=("Arial",12,"bold"),
fg="green",
bg="lightblue").pack(pady=5)

tk.Label(root,text="Vehicle Weight",bg="lightblue").pack()
weight=tk.Entry(root); weight.pack()

tk.Label(root,text="Pressure",bg="lightblue").pack()
pressure=tk.Entry(root); pressure.pack()

tk.Label(root,text="Stress",bg="lightblue").pack()
stress=tk.Entry(root); stress.pack()

tk.Label(root,text="Axles",bg="lightblue").pack()
axles=tk.Entry(root); axles.pack()

tk.Label(root,text="Speed",bg="lightblue").pack()
speed=tk.Entry(root); speed.pack()

tk.Button(root,text="Predict Toll",
bg="green",fg="white",
command=predict).pack(pady=20)

output=tk.Label(root,text="",font=("Arial",14),bg="lightblue")
output.pack()

root.mainloop()