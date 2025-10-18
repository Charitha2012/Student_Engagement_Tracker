from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import router as api_router

# Create the FastAPI application instance
app = FastAPI(title="Student Engagement Tracker API")

# --- FIX FOR CORS ERROR ---
# This middleware will add the necessary headers to allow your frontend
# to communicate with the backend.
origins = [
    "http://127.0.0.1:5500", # The origin for your frontend live server
    "null", # The origin when you open the HTML file directly in the browser
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods (GET, POST, etc.)
    allow_headers=["*"], # Allows all headers
)
# --- END OF FIX ---

# Include the API router
app.include_router(api_router, prefix="/api")

@app.get("/")
def read_root():
    """A simple root endpoint to check if the server is running."""
    return {"status": "ok", "message": "Welcome to the Student Engagement Tracker API"}

