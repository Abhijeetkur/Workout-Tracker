from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


# ─── Auth Schemas ───────────────────────────────────────────────

class UserCreate(BaseModel):
    email: str = Field(..., min_length=5, max_length=255)
    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=6, max_length=128)


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None


# ─── Exercise Schemas ───────────────────────────────────────────

class ExerciseResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    category: str
    muscle_group: str

    class Config:
        from_attributes = True


# ─── Workout Exercise Schemas ───────────────────────────────────

class WorkoutExerciseCreate(BaseModel):
    exercise_id: int
    sets: int = Field(default=0, ge=0)
    reps: int = Field(default=0, ge=0)
    weight: float = Field(default=0.0, ge=0)
    duration_minutes: int = Field(default=0, ge=0)
    notes: Optional[str] = None
    order_index: int = Field(default=0, ge=0)


class WorkoutExerciseResponse(BaseModel):
    id: int
    exercise_id: int
    exercise: ExerciseResponse
    sets: int
    reps: int
    weight: float
    duration_minutes: int
    notes: Optional[str]
    order_index: int

    class Config:
        from_attributes = True


# ─── Workout Schemas ────────────────────────────────────────────

class WorkoutCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=300)
    description: Optional[str] = None
    status: Optional[str] = "pending"
    scheduled_at: Optional[datetime] = None
    comments: Optional[str] = None
    exercises: list[WorkoutExerciseCreate] = []


class WorkoutUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    comments: Optional[str] = None
    exercises: Optional[list[WorkoutExerciseCreate]] = None


class WorkoutResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: Optional[str]
    status: str
    scheduled_at: Optional[datetime]
    comments: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]
    workout_exercises: list[WorkoutExerciseResponse] = []

    class Config:
        from_attributes = True


class WorkoutListResponse(BaseModel):
    id: int
    title: str
    status: str
    scheduled_at: Optional[datetime]
    created_at: datetime
    exercise_count: int = 0

    class Config:
        from_attributes = True


# ─── Report Schemas ─────────────────────────────────────────────

class WorkoutSummary(BaseModel):
    total_workouts: int
    completed_workouts: int
    pending_workouts: int
    cancelled_workouts: int
    total_exercises_performed: int
    total_sets: int
    total_reps: int
    total_weight_lifted: float
    most_used_category: Optional[str]
    most_trained_muscle: Optional[str]


class ProgressEntry(BaseModel):
    date: str
    workouts_completed: int
    total_sets: int
    total_reps: int
    total_weight: float


class ProgressReport(BaseModel):
    period: str
    entries: list[ProgressEntry]
    total_workouts: int
    avg_workouts_per_week: float
