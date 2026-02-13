from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables BEFORE importing routers that might use them
load_dotenv()

from routers import generation, analytics, translation
from utils.logger import setup_logger

logger = setup_logger()

app = FastAPI(
    title="Bharat Content AI",
    description="Multilingual Smart Content Assistant powered by AWS Bedrock",
    version="1.0.0"
)

# CORS (Allow Frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For hackathon, allow all. change for prod.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Error Handling
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global Exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error", "details": str(exc)},
    )

# Include Routers
app.include_router(generation.router, prefix="/api/v1", tags=["Generation"])
app.include_router(analytics.router, prefix="/api/v1", tags=["Analytics"])
app.include_router(translation.router, prefix="/api/v1", tags=["Translation"])

@app.get("/")
def read_root():
    return {"message": "Bharat Content AI Backend is Running 🚀"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
