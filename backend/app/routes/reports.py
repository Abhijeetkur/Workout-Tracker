from datetime import datetime, timedelta
from collections import Counter

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Workout, WorkoutExercise, Exercise, User, WorkoutStatus
from app.schemas import WorkoutSummary, ProgressReport, ProgressEntry
from app.auth import get_current_user

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/summary", response_model=WorkoutSummary)
def get_workout_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get an overall summary of the user's workouts."""
    workouts = (
        db.query(Workout)
        .options(joinedload(Workout.workout_exercises).joinedload(WorkoutExercise.exercise))
        .filter(Workout.user_id == current_user.id)
        .all()
    )

    total = len(workouts)
    completed = sum(1 for w in workouts if w.status == WorkoutStatus.COMPLETED.value)
    pending = sum(1 for w in workouts if w.status in (WorkoutStatus.PENDING.value, WorkoutStatus.IN_PROGRESS.value))
    cancelled = sum(1 for w in workouts if w.status == WorkoutStatus.CANCELLED.value)

    total_exercises = 0
    total_sets = 0
    total_reps = 0
    total_weight = 0.0
    category_counter = Counter()
    muscle_counter = Counter()

    for w in workouts:
        for we in w.workout_exercises:
            total_exercises += 1
            total_sets += we.sets
            total_reps += we.reps * we.sets
            total_weight += we.weight * we.sets * we.reps
            if we.exercise:
                category_counter[we.exercise.category] += 1
                muscle_counter[we.exercise.muscle_group] += 1

    most_category = category_counter.most_common(1)[0][0] if category_counter else None
    most_muscle = muscle_counter.most_common(1)[0][0] if muscle_counter else None

    return WorkoutSummary(
        total_workouts=total,
        completed_workouts=completed,
        pending_workouts=pending,
        cancelled_workouts=cancelled,
        total_exercises_performed=total_exercises,
        total_sets=total_sets,
        total_reps=total_reps,
        total_weight_lifted=total_weight,
        most_used_category=most_category,
        most_trained_muscle=most_muscle,
    )


@router.get("/progress", response_model=ProgressReport)
def get_progress_report(
    days: int = Query(30, ge=7, le=365, description="Number of past days to report on"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Generate a progress report for the specified period, grouped by week."""
    start_date = datetime.utcnow() - timedelta(days=days)

    workouts = (
        db.query(Workout)
        .options(joinedload(Workout.workout_exercises))
        .filter(
            Workout.user_id == current_user.id,
            Workout.status == WorkoutStatus.COMPLETED.value,
            Workout.created_at >= start_date,
        )
        .all()
    )

    # Group by week
    weeks: dict[str, dict] = {}
    for w in workouts:
        week_start = w.created_at - timedelta(days=w.created_at.weekday())
        week_key = week_start.strftime("%Y-%m-%d")
        if week_key not in weeks:
            weeks[week_key] = {"workouts": 0, "sets": 0, "reps": 0, "weight": 0.0}

        weeks[week_key]["workouts"] += 1
        for we in w.workout_exercises:
            weeks[week_key]["sets"] += we.sets
            weeks[week_key]["reps"] += we.reps * we.sets
            weeks[week_key]["weight"] += we.weight * we.sets * we.reps

    entries = []
    for date_key in sorted(weeks.keys()):
        data = weeks[date_key]
        entries.append(
            ProgressEntry(
                date=date_key,
                workouts_completed=data["workouts"],
                total_sets=data["sets"],
                total_reps=data["reps"],
                total_weight=data["weight"],
            )
        )

    total_completed = len(workouts)
    num_weeks = max(days / 7, 1)

    return ProgressReport(
        period=f"Last {days} days",
        entries=entries,
        total_workouts=total_completed,
        avg_workouts_per_week=round(total_completed / num_weeks, 2),
    )
