import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Data load karein
df = pd.read_csv("upi_data.csv")
X = df[['Amount', 'Hour', 'IsNewReceiver']]
y = df['IsFraud']

# Model ko thoda aur smart banate hain
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Model save karein
joblib.dump(model, "model.pkl")
print("Model re-trained successfully!")