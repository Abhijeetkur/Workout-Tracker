import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import api from '../api';
import type { Exercise } from '../types';
import {
  ArrowLeft, Plus, Trash2, Save, Search,
  GripVertical, Dumbbell
} from 'lucide-react';

interface ExerciseEntry {
  exercise_id: number;
  sets: number | string;
  reps: number | string;
  weight: number | string;
  duration_minutes: number | string;
  notes?: string;
  order_index: number;
  _name?: string;
}

export default function WorkoutFormPage() {
  const { id } = useParams();
  const isEdit = Boolean(id);
  const navigate = useNavigate();

  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [scheduledAt, setScheduledAt] = useState('');
  const [comments, setComments] = useState('');
  const [exercises, setExercises] = useState<ExerciseEntry[]>([]);
  const [allExercises, setAllExercises] = useState<Exercise[]>([]);
  const [search, setSearch] = useState('');
  const [showPicker, setShowPicker] = useState(false);
  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    api.get('/exercises').then((res) => setAllExercises(res.data));

    if (isEdit) {
      setLoading(true);
      api
        .get(`/workouts/${id}`)
        .then((res) => {
          const w = res.data;
          setTitle(w.title);
          setDescription(w.description || '');
          setScheduledAt(w.scheduled_at ? w.scheduled_at.slice(0, 16) : '');
          setComments(w.comments || '');
          setExercises(
            w.workout_exercises.map((we: any) => ({
              exercise_id: we.exercise_id,
              sets: we.sets,
              reps: we.reps,
              weight: we.weight,
              duration_minutes: we.duration_minutes,
              notes: we.notes || '',
              order_index: we.order_index,
              _name: we.exercise.name,
            }))
          );
        })
        .finally(() => setLoading(false));
    }
  }, [id]);

  const addExercise = (ex: Exercise) => {
    setExercises((prev) => [
      ...prev,
      {
        exercise_id: ex.id,
        sets: 3,
        reps: 10,
        weight: 0,
        duration_minutes: 0,
        notes: '',
        order_index: prev.length,
        _name: ex.name,
      },
    ]);
    setShowPicker(false);
    setSearch('');
  };

  const removeExercise = (idx: number) => {
    setExercises((prev) => prev.filter((_, i) => i !== idx));
  };

  const updateExercise = (idx: number, field: string, value: any) => {
    setExercises((prev) =>
      prev.map((e, i) => (i === idx ? { ...e, [field]: value } : e))
    );
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (exercises.length === 0) {
      setError('Add at least one exercise');
      return;
    }

    setSaving(true);
    const payload = {
      title,
      description: description || undefined,
      scheduled_at: scheduledAt ? new Date(scheduledAt).toISOString() : undefined,
      comments: comments || undefined,
      exercises: exercises.map((ex, i) => ({
        exercise_id: ex.exercise_id,
        sets: Number(ex.sets) || 0,
        reps: Number(ex.reps) || 0,
        weight: Number(ex.weight) || 0,
        duration_minutes: Number(ex.duration_minutes) || 0,
        notes: ex.notes || undefined,
        order_index: i,
      })),
    };

    try {
      if (isEdit) {
        await api.put(`/workouts/${id}`, payload);
        navigate(`/workouts/${id}`);
      } else {
        const res = await api.post('/workouts', payload);
        navigate(`/workouts/${res.data.id}`);
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to save workout');
    } finally {
      setSaving(false);
    }
  };

  const filteredExercises = allExercises.filter(
    (ex) =>
      ex.name.toLowerCase().includes(search.toLowerCase()) ||
      ex.category.toLowerCase().includes(search.toLowerCase()) ||
      ex.muscle_group.toLowerCase().includes(search.toLowerCase())
  );

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner" />
      </div>
    );
  }

  return (
    <div className="page">
      <div className="detail-header">
        <button className="btn btn-ghost" onClick={() => navigate(-1)}>
          <ArrowLeft size={18} /> Back
        </button>
      </div>

      <h1>{isEdit ? 'Edit Workout' : 'Create Workout'}</h1>

      {error && <div className="alert alert-error">{error}</div>}

      <form onSubmit={handleSubmit} className="workout-form">
        <div className="form-grid">
          <div className="form-group">
            <label htmlFor="wk-title">Title *</label>
            <input
              id="wk-title"
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="e.g., Monday Push Day"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="wk-schedule">Scheduled Date & Time</label>
            <input
              id="wk-schedule"
              type="datetime-local"
              value={scheduledAt}
              onChange={(e) => setScheduledAt(e.target.value)}
            />
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="wk-desc">Description</label>
          <textarea
            id="wk-desc"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Describe your workout plan..."
            rows={3}
          />
        </div>

        <div className="form-group">
          <label htmlFor="wk-comments">Comments</label>
          <textarea
            id="wk-comments"
            value={comments}
            onChange={(e) => setComments(e.target.value)}
            placeholder="Any notes or comments..."
            rows={2}
          />
        </div>

        {/* Exercise picker */}
        <div className="exercise-section">
          <div className="exercise-section-header">
            <h2><Dumbbell size={20} /> Exercises ({exercises.length})</h2>
            <button
              type="button"
              className="btn btn-secondary btn-sm"
              onClick={() => setShowPicker(!showPicker)}
            >
              <Plus size={16} /> Add Exercise
            </button>
          </div>

          {showPicker && (
            <div className="exercise-picker">
              <div className="input-wrapper">
                <Search size={16} />
                <input
                  type="text"
                  placeholder="Search exercises by name, category, or muscle..."
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  autoFocus
                />
              </div>
              <div className="exercise-picker-list">
                {filteredExercises.slice(0, 15).map((ex) => (
                  <button
                    key={ex.id}
                    type="button"
                    className="exercise-picker-item"
                    onClick={() => addExercise(ex)}
                  >
                    <div>
                      <span className="exercise-picker-name">{ex.name}</span>
                      <span className="exercise-picker-meta">
                        {ex.category} · {ex.muscle_group.replace('_', ' ')}
                      </span>
                    </div>
                    <Plus size={16} />
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Exercise entries */}
          <div className="exercise-entries">
            {exercises.map((ex, idx) => (
              <div key={idx} className="exercise-entry">
                <div className="exercise-entry-header">
                  <div className="exercise-entry-grip">
                    <GripVertical size={16} />
                    <span className="exercise-entry-order">{idx + 1}</span>
                    <span className="exercise-entry-name">{ex._name || `Exercise #${ex.exercise_id}`}</span>
                  </div>
                  <button
                    type="button"
                    className="icon-btn icon-btn-danger"
                    onClick={() => removeExercise(idx)}
                  >
                    <Trash2 size={14} />
                  </button>
                </div>
                <div className="exercise-entry-fields">
                  <div className="form-group compact">
                    <label>Sets</label>
                    <input
                      type="number"
                      min={0}
                      value={ex.sets}
                      onChange={(e) => updateExercise(idx, 'sets', e.target.value)}
                    />
                  </div>
                  <div className="form-group compact">
                    <label>Reps</label>
                    <input
                      type="number"
                      min={0}
                      value={ex.reps}
                      onChange={(e) => updateExercise(idx, 'reps', e.target.value)}
                    />
                  </div>
                  <div className="form-group compact">
                    <label>Weight (kg)</label>
                    <input
                      type="number"
                      min={0}
                      step={0.5}
                      value={ex.weight}
                      onChange={(e) => updateExercise(idx, 'weight', e.target.value)}
                    />
                  </div>
                  <div className="form-group compact">
                    <label>Duration (min)</label>
                    <input
                      type="number"
                      min={0}
                      value={ex.duration_minutes}
                      onChange={(e) =>
                        updateExercise(idx, 'duration_minutes', e.target.value)
                      }
                    />
                  </div>
                </div>
                <div className="form-group compact">
                  <label>Notes</label>
                  <input
                    type="text"
                    value={ex.notes || ''}
                    onChange={(e) => updateExercise(idx, 'notes', e.target.value)}
                    placeholder="Optional notes..."
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="form-actions">
          <button type="button" className="btn btn-ghost" onClick={() => navigate(-1)}>
            Cancel
          </button>
          <button type="submit" className="btn btn-primary" disabled={saving}>
            <Save size={16} />
            {saving ? 'Saving...' : isEdit ? 'Update Workout' : 'Create Workout'}
          </button>
        </div>
      </form>
    </div>
  );
}
