"""FastAPI Application for Data Ingestion Service"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .api import upload, events, db_pull

app = FastAPI(
    title="Data Ingestion API",
    description="API for ingesting data into the platform",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(upload.router)
app.include_router(events.router)
app.include_router(db_pull.router)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Data Ingestion API is running",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/api/upload",
            "events": "/api/events",
            "database": "/api/db",
            "health": "/health"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
