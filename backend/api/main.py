from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import analytics, runs, providers, summary

app = FastAPI(
    title="DEX Aggregator Benchmark API",
    description="Comprehensive API for accessing DEX aggregator benchmark data",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # Vite default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the DEX Aggregator Benchmarking API"}

# Include routers
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
app.include_router(runs.router, prefix="/runs", tags=["runs"])
app.include_router(providers.router, prefix="/provider-results", tags=["providers"])
app.include_router(summary.router, prefix="/summary", tags=["summary"]) 