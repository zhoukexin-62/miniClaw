"""FastAPI main application for miniClaw."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from backend.api.routes import router
from backend.agent.config import config

# Create FastAPI app
app = FastAPI(
    title="miniClaw API",
    description="AI Desktop Assistant API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api", tags=["chat"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "miniClaw API",
        "version": "1.0.0",
        "status": "running"
    }


def main():
    """Run the application."""
    # Validate configuration
    try:
        config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}")
        print("Please set MINIMAX_API_KEY in your environment or .env file")

    # Run server
    uvicorn.run(
        "backend.api.main:app",
        host=config.HOST,
        port=config.PORT,
        reload=True
    )


if __name__ == "__main__":
    main()
