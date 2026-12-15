"""FastAPI application entry point."""
import os


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
    
    # import router
from app.routes import router

app = FastAPI(
    title="Wine QualityAPI",
    description="predicts whether a wine is of good (qaulity 6+) from its"
    "physiochemical properties, using a Random Forest Classifier",
    version="1.0.0",
    )

# CORS: comma-separated origins may be supplied through ALLOWED_ORIGINS.
# Local Vite development origins are allowed by default.
_origins = [
    o.strip()
    for o in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,https://wine-quality-predictor-gamma.vercel.app/"
    ).split(",")
    if o.strip()
]
_origins = [origin.rstrip("/") for origin in _origins]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


app.include_router(
        router=router,
        prefix="/models"
    )

@app.get("/")
def home():
    return {"message": "Welcome to the Wine Quality model API!", "docs": "/"}


@app.get("/health")
def health():
    return {"status": "ok"}