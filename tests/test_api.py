import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT_DIR))
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
import sys

# Mock model loading before importing main.py
mock_model = MagicMock()
mock_model.predict.return_value = [35.75]

with patch("joblib.load", return_value=mock_model):
    from backend.app import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "Food Delivery Prediction API is running!"
    )


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model_loaded"] is True


def test_prediction_success():
    payload = {
        "distance_km": 5.5,
        "preparation_time_min": 15,
        "traffic_level": "High",
        "weather": "Clear",
        "vehicle_type": "Bike",
        "time_of_day": "Evening",
        "day_type": "Weekday",
        "delivery_person_experience_years": 2.5,
        "order_type": "Food"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert result["success"] is True
    assert result["predicted_delivery_time_min"] == 35.75
    assert "Estimated delivery time" in result["message"]


def test_prediction_invalid_distance():
    payload = {
        "distance_km": -5,
        "preparation_time_min": 15,
        "traffic_level": "High",
        "weather": "Clear",
        "vehicle_type": "Bike",
        "time_of_day": "Evening",
        "day_type": "Weekday",
        "delivery_person_experience_years": 2.5,
        "order_type": "Food"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_prediction_missing_field():
    payload = {
        "distance_km": 5.5,
        "preparation_time_min": 15,
        "traffic_level": "High"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422