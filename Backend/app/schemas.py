from pydantic import BaseModel, ConfigDict, Field


class WineFeatures(BaseModel):
    fixed_acidity: float = Field(..., ge=0, le=30, description="Fixed acidity of the wine")
    volatile_acidity: float = Field(..., ge=0, le=3, description="Volatile acidity of the wine")
    citric_acid: float = Field(..., ge=0, le=2, description="Citric acid content of the wine")
    residual_sugar: float = Field(..., ge=0, le=50, description="Residual sugar content of the wine")
    chlorides: float = Field(..., ge=0, le=1.5, description="Chloride content of the wine")
    free_sulfur_dioxide: float = Field(..., ge=0, le=200, description="Free sulfur dioxide content of the wine")
    total_sulfur_dioxide: float = Field(..., ge=0, le=500, description="Total sulfur dioxide content of the wine")
    density: float = Field(..., ge=0.9, le=1.1, description="Density of the wine")
    pH: float = Field(..., ge=1, le=7, description="pH level of the wine")
    sulphates: float = Field(..., ge=0, le=5, description="Sulfate content of the wine")
    alcohol: float = Field(..., ge=0, le=25, description="Alcohol content of the wine")

    model_config = ConfigDict(
        json_schema_extra={
           "example": {
              "fixed_acidity": 7.4,
              "volatile_acidity": 0.7,
              "citric_acid": 0.0,
              "residual_sugar": 1.9,
              "chlorides": 0.076,
              "free_sulfur_dioxide": 11,
              "total_sulfur_dioxide": 34,
              "density": 0.9978,
              "pH": 3.51,
              "sulphates": 0.56,
              "alcohol": 9.4
          }
      }
  )

class Probabilities(BaseModel):
    not_good: float = Field(..., description="Probability the wine is rated 5 or lower")
    good: float = Field(..., description="Probability the wine is rated 6 or higher")

class PredictionResponse(BaseModel):
    predicted_quality: int = Field(..., description="1 = good (quality 6+), 0 = not good (quality 5 or lower)")
    label: str = Field(..., description='"Good or Not Good"')
    confidence: float = Field(..., description="Probability of the prediicted class (0-1)")
    probabilities: Probabilities
    message: str