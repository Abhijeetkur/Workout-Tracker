export interface User {
  id: number;
  email: string;
  username: string;
  created_at: string;
}

export interface Exercise {
  id: number;
  name: string;
  description: string | null;
  category: string;
  muscle_group: string;
}

export interface WorkoutExercise {
  id: number;
  exercise_id: number;
  exercise: Exercise;
  sets: number;
  reps: number;
  weight: number;
  duration_minutes: number;
  notes: string | null;
  order_index: number;
}

export interface WorkoutExerciseCreate {
  exercise_id: number;
  sets: number;
  reps: number;
  weight: number;
  duration_minutes: number;
  notes?: string;
  order_index: number;
}

export interface Workout {
  id: number;
  user_id: number;
  title: string;
  description: string | null;
  status: string;
  scheduled_at: string | null;
  comments: string | null;
  created_at: string;
  updated_at: string | null;
  workout_exercises: WorkoutExercise[];
}

export interface WorkoutListItem {
  id: number;
  title: string;
  status: string;
  scheduled_at: string | null;
  created_at: string;
  exercise_count: number;
}

export interface WorkoutCreate {
  title: string;
  description?: string;
  status?: string;
  scheduled_at?: string;
  comments?: string;
  exercises: WorkoutExerciseCreate[];
}

export interface WorkoutUpdate {
  title?: string;
  description?: string;
  status?: string;
  scheduled_at?: string;
  comments?: string;
  exercises?: WorkoutExerciseCreate[];
}

export interface WorkoutSummary {
  total_workouts: number;
  completed_workouts: number;
  pending_workouts: number;
  cancelled_workouts: number;
  total_exercises_performed: number;
  total_sets: number;
  total_reps: number;
  total_weight_lifted: number;
  most_used_category: string | null;
  most_trained_muscle: string | null;
}

export interface ProgressEntry {
  date: string;
  workouts_completed: number;
  total_sets: number;
  total_reps: number;
  total_weight: number;
}

export interface ProgressReport {
  period: string;
  entries: ProgressEntry[];
  total_workouts: number;
  avg_workouts_per_week: number;
}

export interface AuthToken {
  access_token: string;
  token_type: string;
}
