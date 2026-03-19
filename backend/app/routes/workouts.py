from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from typing import Optional

from app.database import get_db
from app.models import Workout, WorkoutExercise, Exercise, User, WorkoutStatus
from app.schemas import (
    WorkoutCreate, WorkoutUpdate, WorkoutResponse, WorkoutListResponse,
)
from app.auth import get_current_user

router = APIRouter(prefix="/api/workouts", tags=["Workouts"])


@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
def create_workout(
    data: WorkoutCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new workout plan with exercises."""
    # Validate exercise IDs exist
    for we in data.exercises:
        if not db.query(Exercise).filter(Exercise.id == we.exercise_id).first():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Exercise with id {we.exercise_id} not found",
            )

    workout = Workout(
        user_id=current_user.id,
        title=data.title,
        description=data.description,
        status=data.status or WorkoutStatus.PENDING.value,
        scheduled_at=data.scheduled_at,
        comments=data.comments,
    )
    db.add(workout)
    db.flush()

    for we in data.exercises:
        workout_exercise = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=we.exercise_id,
            sets=we.sets,
            reps=we.reps,
            weight=we.weight,
            duration_minutes=we.duration_minutes,
            notes=we.notes,
            order_index=we.order_index,
        )
        db.add(workout_exercise)

    db.commit()
    db.refresh(workout)

    # Eager load relationships
    workout = (
        db.query(Workout)
        .options(joinedload(Workout.workout_exercises).joinedload(WorkoutExercise.exercise))
        .filter(Workout.id == workout.id)
        .first()
    )
    return workout


@router.get("/", response_model=list[WorkoutListResponse])
def list_workouts(
    status_filter: Optional[str] = Query(None, alias="status", description="Filter by status"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all workouts for the current user, sorted by scheduled date."""
    query = db.query(Workout).filter(Workout.user_id == current_user.id)
    if status_filter:
        query = query.filter(Workout.status == status_filter)

    workouts = query.order_by(Workout.scheduled_at.desc().nullslast(), Workout.created_at.desc()).all()

    result = []
    for w in workouts:
        result.append(
            WorkoutListResponse(
                id=w.id,
                title=w.title,
                status=w.status,
                scheduled_at=w.scheduled_at,
                created_at=w.created_at,
                exercise_count=len(w.workout_exercises),
            )
        )
    return result


@router.get("/{workout_id}", response_model=WorkoutResponse)
def get_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get full details of a specific workout."""
    workout = (
        db.query(Workout)
        .options(joinedload(Workout.workout_exercises).joinedload(WorkoutExercise.exercise))
        .filter(Workout.id == workout_id, Workout.user_id == current_user.id)
        .first()
    )
    if not workout:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workout not found")
    return workout


@router.put("/{workout_id}", response_model=WorkoutResponse)
def update_workout(
    workout_id: int,
    data: WorkoutUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update an existing workout. Can update metadata and/or replace exercises."""
    workout = (
        db.query(Workout)
        .filter(Workout.id == workout_id, Workout.user_id == current_user.id)
        .first()
    )
    if not workout:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workout not found")

    if data.title is not None:
        workout.title = data.title
    if data.description is not None:
        workout.description = data.description
    if data.status is not None:
        workout.status = data.status
    if data.scheduled_at is not None:
        workout.scheduled_at = data.scheduled_at
    if data.comments is not None:
        workout.comments = data.comments

    # Replace exercises if provided
    if data.exercises is not None:
        # Validate exercise IDs
        for we in data.exercises:
            if not db.query(Exercise).filter(Exercise.id == we.exercise_id).first():
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Exercise with id {we.exercise_id} not found",
                )
        # Delete existing
        db.query(WorkoutExercise).filter(WorkoutExercise.workout_id == workout.id).delete()
        # Add new
        for we in data.exercises:
            workout_exercise = WorkoutExercise(
                workout_id=workout.id,
                exercise_id=we.exercise_id,
                sets=we.sets,
                reps=we.reps,
                weight=we.weight,
                duration_minutes=we.duration_minutes,
                notes=we.notes,
                order_index=we.order_index,
            )
            db.add(workout_exercise)

    db.commit()

    # Re-fetch with relationships
    workout = (
        db.query(Workout)
        .options(joinedload(Workout.workout_exercises).joinedload(WorkoutExercise.exercise))
        .filter(Workout.id == workout_id)
        .first()
    )
    return workout


@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete a workout and all its associated exercises."""
    workout = (
        db.query(Workout)
        .filter(Workout.id == workout_id, Workout.user_id == current_user.id)
        .first()
    )
    if not workout:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workout not found")

    db.delete(workout)
    db.commit()
    return None
