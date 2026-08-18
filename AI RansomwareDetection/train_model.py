from sklearn.ensemble import IsolationForest
import joblib

normal_data = [[10], [15], [20], [25], [18], [22]]

model = IsolationForest(contamination=0.05)
model.fit(normal_data)

joblib.dump(model, "model.pkl")
print("Model trained successfully.")
