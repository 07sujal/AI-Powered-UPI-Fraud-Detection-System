from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import uvicorn
import os

# 1. Initialize the App
app = FastAPI()

# 2. Setup CORS (Crucial for connecting your Frontend to your Backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Load the Model
model = joblib.load("model.pkl")

# 4. API Endpoint
@app.get("/predict")
def predict(amount: int, hour: int, is_new: int):
    # Get probability from the model
    proba = model.predict_proba([[amount, hour, is_new]])[0]
    fraud_prob = proba[1] 
    
    # Logic: Fraud probability > 0.5 is flagged as FRAUD
    result = "FRAUD" if fraud_prob > 0.5 else "SAFE"
    return {"Transaction_Status": result, "Confidence": float(f"{fraud_prob:.2f}")}

# 5. Deployment Setup (This ensures it runs correctly on Render)
if __name__ == "__main__":
    # Render assigns a port automatically using environment variables
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run("app:app", host="0.0.0.0", port=port)