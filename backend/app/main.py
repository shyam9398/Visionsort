from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config.settings import settings
from app.api.predict import router as predict_router
from app.api.history import router as history_router

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="AI Powered Waste Classification System"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home Route
@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Welcome to VisionSort 🚀"
    }

# AI Prediction Route
app.include_router(
    predict_router,
    tags=["Prediction"]
)

# History Route
app.include_router(
    history_router,
    tags=["History"]
)

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)