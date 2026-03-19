import os
from datetime import timedelta

# Database
# Update "postgres:postgres" to your pgAdmin username and password if different
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:123@localhost:5432/workout_tracker")

# JWT
SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production-2024")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

# CORS
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
