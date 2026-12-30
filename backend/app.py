
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
import pandas as pd

app = FastAPI(
    title="Food Delivery Time Prediction API",
    description="Predict food delivery time using Machine Learning",
    version="1.0.0"
)

# Load trained model
model = joblib.load("delivery_model.pkl")


# Input validation
class DeliveryInput(BaseModel):

    distance_km: float = Field(gt=0)
    preparation_time_min: float = Field(ge=0)

    traffic_level: str
    weather: str
    vehicle_type: str
    time_of_day: str
    day_type: str

    delivery_person_experience_years: float = Field(ge=0)

    order_type: str


@app.get("/")
def home():
    return {
        "message": "Food Delivery Prediction API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict_delivery(data: DeliveryInput):

    try:

        input_data = pd.DataFrame([{
            "distance_km": data.distance_km,
            "preparation_time_min": data.preparation_time_min,
            "traffic_level": data.traffic_level,
            "weather": data.weather,
            "vehicle_type": data.vehicle_type,
            "time_of_day": data.time_of_day,
            "day_type": data.day_type,
            "delivery_person_experience_years":
                data.delivery_person_experience_years,
            "order_type": data.order_type
        }])

        prediction = model.predict(input_data)

        predicted_time = round(float(prediction[0]), 2)

        return {
            "success": True,
            "predicted_delivery_time_min": predicted_time,
            "message": f"Estimated delivery time: {predicted_time} minutes"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )