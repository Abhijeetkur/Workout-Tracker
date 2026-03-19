import { useEffect, useState } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import api from '../api';
import type { Workout } from '../types';
import {
  ArrowLeft, Edit, Trash2, Calendar, Clock,
  Dumbbell, MessageSquare, CheckCircle, XCircle, Loader, Weight
} from 'lucide-react';

export default function WorkoutDetailPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [workout, setWorkout] = useState<Workout | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .get(`/workouts/${id}`)
      .then((res) => setWorkout(res.data))
      .catch(() => navigate('/workouts'))
      .finally(() => setLoading(false));
  }, [id]);

  const handleDelete = async () => {
    if (!confirm('Delete this workout?')) return;
    await api.delete(`/workouts/${id}`);
    navigate('/workouts');
  };

  const updateStatus = async (status: string) => {
    const res = await api.put(`/workouts/${id}`, { status });
    setWorkout(res.data);
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner" />
      </div>
    );
  }

  if (!workout) return null;

  return (
    <div className="page">
      <div className="detail-header">
        <button className="btn btn-ghost" onClick={() => navigate('/workouts')}>
          <ArrowLeft size={18} /> Back
        </button>
        <div className="detail-actions">
          <Link to={`/workouts/${id}/edit`} className="btn btn-secondary">
            <Edit size={16} /> Edit
          </Link>
          <button className="btn btn-danger" onClick={handleDelete}>
            <Trash2 size={16} /> Delete
          </button>
        </div>
      </div>

      <div className="detail-content">
        <div className="detail-main">
          <div className="detail-title-row">
            <h1>{workout.title}</h1>
            <span
              className={`status-badge status-${workout.status}`}
              style={{ fontSize: '0.9rem' }}
            >
              {workout.status.replace('_', ' ')}
            </span>
          </div>

          {workout.description && (
            <p className="detail-description">{workout.description}</p>
          )}

          <div className="detail-meta-row">
            <span>
              <Calendar size={16} />
              {workout.scheduled_at
                ? new Date(workout.scheduled_at).toLocaleString()
                : 'Not scheduled'}
            </span>
            <span>
              <Clock size={16} />
              Created {new Date(workout.created_at).toLocaleDateString()}
            </span>
          </div>

          {/* Status Actions */}
          <div className="status-actions">
            <span>Update Status:</span>
            {workout.status !== 'in_progress' && (
              <button className="btn btn-sm btn-info" onClick={() => updateStatus('in_progress')}>
                <Loader size={14} /> Start
              </button>
            )}
            {workout.status !== 'completed' && (
              <button className="btn btn-sm btn-success" onClick={() => updateStatus('completed')}>
                <CheckCircle size={14} /> Complete
              </button>
            )}
            {workout.status !== 'cancelled' && (
              <button className="btn btn-sm btn-warning" onClick={() => updateStatus('cancelled')}>
                <XCircle size={14} /> Cancel
              </button>
            )}
          </div>

          {/* Comments */}
          {workout.comments && (
            <div className="detail-comments">
              <h3><MessageSquare size={18} /> Comments</h3>
              <p>{workout.comments}</p>
            </div>
          )}

          {/* Exercises */}
          <h2 className="section-title">
            <Dumbbell size={20} /> Exercises ({workout.workout_exercises.length})
          </h2>

          <div className="exercise-list-detail">
            {workout.workout_exercises
              .sort((a, b) => a.order_index - b.order_index)
              .map((we, i) => (
                <div key={we.id} className="exercise-detail-card">
                  <div className="exercise-order">{i + 1}</div>
                  <div className="exercise-detail-info">
                    <h4>{we.exercise.name}</h4>
                    <span className="exercise-category">
                      {we.exercise.category} · {we.exercise.muscle_group.replace('_', ' ')}
                    </span>
                    <div className="exercise-metrics">
                      {we.sets > 0 && <span className="metric">{we.sets} sets</span>}
                      {we.reps > 0 && <span className="metric">{we.reps} reps</span>}
                      {we.weight > 0 && (
                        <span className="metric">
                          <Weight size={12} /> {we.weight} kg
                        </span>
                      )}
                      {we.duration_minutes > 0 && (
                        <span className="metric">
                          <Clock size={12} /> {we.duration_minutes} min
                        </span>
                      )}
                    </div>
                    {we.notes && <p className="exercise-notes">{we.notes}</p>}
                  </div>
                </div>
              ))}
          </div>
        </div>
      </div>
    </div>
  );
}
