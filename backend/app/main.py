from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

# Lifespan function to handle startup and shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup 
    print("Starting up the FilaCheck SV API...")
    yield
    # Shutdown 
    print("Shutting down the FilaCheck SV API...")

app = FastAPI(
    title="FilaCheck SV API",
    description="API for FilaCheck SV service",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)

# Root endpoint
@app.get("/")
def read_root():
    return { "message": "FilaCheck SV API is running!" }

# Health check endpoint
@app.get("/health")
def health_check():
    return { "status": "healthy" }