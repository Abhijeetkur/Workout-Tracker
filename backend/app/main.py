from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import FRONTEND_URL
from app.database import engine, Base, SessionLocal
from app.routes import auth, exercises, workouts, reports
from app.seed import seed_exercises

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Workout Tracker API",
    description=(
        "A RESTful API for tracking workouts and progress. "
        "Users can sign up, create workout plans with exercises, "
        "schedule workouts, and generate progress reports."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL, "http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(exercises.router)
app.include_router(workouts.router)
app.include_router(reports.router)


@app.on_event("startup")
def on_startup():
    """Seed the database with exercises on startup."""
    db = SessionLocal()
    try:
        added = seed_exercises(db)
        if added > 0:
            print(f"✅ Seeded {added} exercises into the database.")
        else:
            print("✅ Exercises already seeded.")
    finally:
        db.close()


@app.get("/", tags=["Health"])
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "app": "Workout Tracker API", "version": "1.0.0"}
