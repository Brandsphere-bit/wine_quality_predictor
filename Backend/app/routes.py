#create the router from model api
from fastapi import APIRouter

from app.schemas import PredictionResponse, WineFeatures
from app.services.prediction import predict_wine_quality


router = APIRouter(
    tags=["Models"],
)

@router.post("/predict", response_model=PredictionResponse)
def predict(features: WineFeatures):
    result = predict_wine_quality(features)
    return {
        **result,
        "message": "Prediction successful!",
    }