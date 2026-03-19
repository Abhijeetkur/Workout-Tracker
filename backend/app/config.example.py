import os
from datetime import timedelta

# Database
# Update "postgres:password" to your pgAdmin username and password if different
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/workout_tracker")

# JWT
# Change the secret key below to a secure, randomly generated string in production
SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

# CORS
# Update the frontend URL as needed (e.g., your deployed frontend URL)
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
