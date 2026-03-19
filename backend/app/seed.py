"""
Exercise Data Seeder
Populates the database with a comprehensive list of exercises
across different categories and muscle groups.
"""

from sqlalchemy.orm import Session
from app.models import Exercise


EXERCISES = [
    # ─── Chest ──────────────────────────────
    {"name": "Bench Press", "description": "Lie on a flat bench and press a barbell upward from chest level.", "category": "strength", "muscle_group": "chest"},
    {"name": "Incline Dumbbell Press", "description": "Press dumbbells upward on an inclined bench to target upper chest.", "category": "strength", "muscle_group": "chest"},
    {"name": "Push-Ups", "description": "Classic bodyweight exercise. Keep body straight, lower chest to floor.", "category": "strength", "muscle_group": "chest"},
    {"name": "Chest Flyes", "description": "Lie on bench, open arms wide with dumbbells, then squeeze together.", "category": "strength", "muscle_group": "chest"},
    {"name": "Cable Crossover", "description": "Stand between cable towers and bring handles together in front of chest.", "category": "strength", "muscle_group": "chest"},

    # ─── Back ───────────────────────────────
    {"name": "Deadlift", "description": "Lift a loaded barbell from the floor to hip level with a straight back.", "category": "strength", "muscle_group": "back"},
    {"name": "Pull-Ups", "description": "Hang from a bar and pull your chin above it using back and arm muscles.", "category": "strength", "muscle_group": "back"},
    {"name": "Bent-Over Rows", "description": "Bend at the hips and row a barbell towards your lower chest.", "category": "strength", "muscle_group": "back"},
    {"name": "Lat Pulldown", "description": "Pull a wide bar attachment down to chest level on a cable machine.", "category": "strength", "muscle_group": "back"},
    {"name": "Seated Cable Row", "description": "Sit at a cable machine and pull the handle toward your torso.", "category": "strength", "muscle_group": "back"},

    # ─── Shoulders ──────────────────────────
    {"name": "Overhead Press", "description": "Press a barbell from shoulder level overhead to full arm extension.", "category": "strength", "muscle_group": "shoulders"},
    {"name": "Lateral Raises", "description": "Raise dumbbells to the sides until arms are parallel to the floor.", "category": "strength", "muscle_group": "shoulders"},
    {"name": "Front Raises", "description": "Raise dumbbells in front of you to shoulder height.", "category": "strength", "muscle_group": "shoulders"},
    {"name": "Face Pulls", "description": "Pull a rope attachment towards your face on a cable machine.", "category": "strength", "muscle_group": "shoulders"},
    {"name": "Arnold Press", "description": "Rotating dumbbell press named after Arnold Schwarzenegger.", "category": "strength", "muscle_group": "shoulders"},

    # ─── Biceps ─────────────────────────────
    {"name": "Barbell Curl", "description": "Curl a barbell from arms extended to shoulders with biceps.", "category": "strength", "muscle_group": "biceps"},
    {"name": "Hammer Curl", "description": "Curl dumbbells with palms facing each other (neutral grip).", "category": "strength", "muscle_group": "biceps"},
    {"name": "Concentration Curl", "description": "Sit and curl a dumbbell with your elbow braced against your inner thigh.", "category": "strength", "muscle_group": "biceps"},
    {"name": "Preacher Curl", "description": "Curl a barbell or dumbbells while arms rest on a preacher bench pad.", "category": "strength", "muscle_group": "biceps"},

    # ─── Triceps ────────────────────────────
    {"name": "Tricep Dips", "description": "Lower and raise your body on parallel bars focusing on triceps.", "category": "strength", "muscle_group": "triceps"},
    {"name": "Skull Crushers", "description": "Lie on a bench and lower a barbell to your forehead, then extend.", "category": "strength", "muscle_group": "triceps"},
    {"name": "Tricep Pushdown", "description": "Push a cable bar attachment downward, keeping elbows at your sides.", "category": "strength", "muscle_group": "triceps"},
    {"name": "Overhead Tricep Extension", "description": "Hold a dumbbell overhead and lower it behind your head, then extend.", "category": "strength", "muscle_group": "triceps"},

    # ─── Legs ───────────────────────────────
    {"name": "Barbell Squat", "description": "Place barbell on upper back, lower into a squat, then stand up.", "category": "strength", "muscle_group": "legs"},
    {"name": "Leg Press", "description": "Push a weighted platform away from you using your legs.", "category": "strength", "muscle_group": "legs"},
    {"name": "Lunges", "description": "Step forward and lower your body until both knees are at 90 degrees.", "category": "strength", "muscle_group": "legs"},
    {"name": "Leg Curl", "description": "Curl your legs against resistance on a leg curl machine.", "category": "strength", "muscle_group": "legs"},
    {"name": "Leg Extension", "description": "Extend your legs against resistance on a leg extension machine.", "category": "strength", "muscle_group": "legs"},
    {"name": "Romanian Deadlift", "description": "Hinge at hips with slight knee bend, lowering barbell along legs.", "category": "strength", "muscle_group": "legs"},

    # ─── Glutes ─────────────────────────────
    {"name": "Hip Thrust", "description": "Lean against a bench and thrust hips upward with a barbell across lap.", "category": "strength", "muscle_group": "glutes"},
    {"name": "Glute Bridge", "description": "Lie on your back and push hips upward squeezing the glutes.", "category": "strength", "muscle_group": "glutes"},
    {"name": "Bulgarian Split Squat", "description": "Single-leg squat with rear foot elevated on a bench.", "category": "strength", "muscle_group": "glutes"},

    # ─── Calves ─────────────────────────────
    {"name": "Standing Calf Raise", "description": "Rise up on your toes while standing with weight on your shoulders.", "category": "strength", "muscle_group": "calves"},
    {"name": "Seated Calf Raise", "description": "Raise your heels while seated with weight on your knees.", "category": "strength", "muscle_group": "calves"},

    # ─── Core ───────────────────────────────
    {"name": "Plank", "description": "Hold a push-up position with your body in a straight line.", "category": "strength", "muscle_group": "core"},
    {"name": "Crunches", "description": "Lie on your back and curl your upper body toward your knees.", "category": "strength", "muscle_group": "core"},
    {"name": "Russian Twist", "description": "Sit with knees bent, lean back slightly, and twist torso side to side.", "category": "strength", "muscle_group": "core"},
    {"name": "Hanging Leg Raise", "description": "Hang from a bar and raise your legs to hip level or above.", "category": "strength", "muscle_group": "core"},
    {"name": "Ab Rollout", "description": "Kneel and roll an ab wheel forward then pull back to starting position.", "category": "strength", "muscle_group": "core"},

    # ─── Cardio ─────────────────────────────
    {"name": "Running", "description": "Steady-state or interval running for cardiovascular endurance.", "category": "cardio", "muscle_group": "full_body"},
    {"name": "Cycling", "description": "Stationary or outdoor cycling for cardio fitness.", "category": "cardio", "muscle_group": "legs"},
    {"name": "Jump Rope", "description": "Skip rope at various speeds for cardio and coordination.", "category": "cardio", "muscle_group": "full_body"},
    {"name": "Rowing Machine", "description": "Full-body cardio exercise using a rowing machine.", "category": "cardio", "muscle_group": "full_body"},
    {"name": "Swimming", "description": "Swim laps for full-body cardiovascular exercise.", "category": "cardio", "muscle_group": "full_body"},
    {"name": "Stair Climber", "description": "Climb stairs on a machine for lower body cardio.", "category": "cardio", "muscle_group": "legs"},
    {"name": "Elliptical", "description": "Low-impact cardio on an elliptical machine.", "category": "cardio", "muscle_group": "full_body"},

    # ─── Flexibility ────────────────────────
    {"name": "Hamstring Stretch", "description": "Stretch the back of your thighs by reaching for your toes.", "category": "flexibility", "muscle_group": "legs"},
    {"name": "Quad Stretch", "description": "Stand and pull one foot toward your glutes to stretch the quad.", "category": "flexibility", "muscle_group": "legs"},
    {"name": "Shoulder Stretch", "description": "Cross one arm across your body and hold for shoulder flexibility.", "category": "flexibility", "muscle_group": "shoulders"},
    {"name": "Cat-Cow Stretch", "description": "Alternate between arching and rounding your back on all fours.", "category": "flexibility", "muscle_group": "back"},
    {"name": "Pigeon Pose", "description": "Hip-opening stretch from yoga targeting the hip flexors.", "category": "flexibility", "muscle_group": "glutes"},
    {"name": "Child's Pose", "description": "Kneel with arms extended forward, resting forehead on the floor.", "category": "flexibility", "muscle_group": "back"},

    # ─── Plyometrics ────────────────────────
    {"name": "Box Jumps", "description": "Jump onto a raised platform from a standing position.", "category": "plyometrics", "muscle_group": "legs"},
    {"name": "Burpees", "description": "Full-body exercise combining squat, push-up, and jump.", "category": "plyometrics", "muscle_group": "full_body"},
    {"name": "Mountain Climbers", "description": "From push-up position, quickly alternate driving knees to chest.", "category": "plyometrics", "muscle_group": "core"},
    {"name": "Tuck Jumps", "description": "Jump vertically and bring knees toward chest at peak.", "category": "plyometrics", "muscle_group": "legs"},

    # ─── Balance ────────────────────────────
    {"name": "Single-Leg Stand", "description": "Stand on one leg for as long as possible to improve balance.", "category": "balance", "muscle_group": "legs"},
    {"name": "Bosu Ball Squat", "description": "Perform squats while standing on a Bosu ball for stability.", "category": "balance", "muscle_group": "legs"},
    {"name": "Yoga Tree Pose", "description": "Stand on one leg with the other foot pressed against inner thigh.", "category": "balance", "muscle_group": "full_body"},
]


def seed_exercises(db: Session) -> int:
    """Seed the database with exercises. Returns the number of exercises added."""
    existing = {e.name for e in db.query(Exercise.name).all()}
    added = 0

    for exercise_data in EXERCISES:
        if exercise_data["name"] not in existing:
            exercise = Exercise(**exercise_data)
            db.add(exercise)
            added += 1

    if added > 0:
        db.commit()
    return added
