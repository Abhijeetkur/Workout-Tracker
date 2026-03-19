import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import api from '../api';
import type { WorkoutListItem } from '../types';
import {
  Plus, Trash2, Edit, Clock, Filter,
  Dumbbell, Calendar, CheckCircle, XCircle, Loader
} from 'lucide-react';

export default function WorkoutsPage() {
  const [workouts, setWorkouts] = useState<WorkoutListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [statusFilter, setStatusFilter] = useState('');
  const navigate = useNavigate();

  const fetchWorkouts = () => {
    setLoading(true);
    const params = statusFilter ? { status: statusFilter } : {};
    api
      .get('/workouts', { params })
      .then((res) => setWorkouts(res.data))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchWorkouts();
  }, [statusFilter]);

  const deleteWorkout = async (id: number, e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (!confirm('Delete this workout?')) return;
    await api.delete(`/workouts/${id}`);
    setWorkouts((prev) => prev.filter((w) => w.id !== id));
  };

  const statusIcons: Record<string, React.ReactNode> = {
    pending: <Clock size={14} />,
    in_progress: <Loader size={14} />,
    completed: <CheckCircle size={14} />,
    cancelled: <XCircle size={14} />,
  };

  const formatDate = (date: string | null) => {
    if (!date) return 'Unscheduled';
    return new Date(date).toLocaleDateString('en-US', {
      weekday: 'short',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>My Workouts</h1>
          <p className="subtitle">Manage and track your workout plans</p>
        </div>
        <Link to="/workouts/new" className="btn btn-primary">
          <Plus size={18} /> New Workout
        </Link>
      </div>

      {/* Filters */}
      <div className="filters-bar">
        <Filter size={16} />
        <button
          className={`filter-chip ${statusFilter === '' ? 'active' : ''}`}
          onClick={() => setStatusFilter('')}
        >
          All
        </button>
        {['pending', 'in_progress', 'completed', 'cancelled'].map((s) => (
          <button
            key={s}
            className={`filter-chip ${statusFilter === s ? 'active' : ''}`}
            onClick={() => setStatusFilter(s)}
          >
            {statusIcons[s]} {s.replace('_', ' ')}
          </button>
        ))}
      </div>

      {loading ? (
        <div className="loading-container">
          <div className="spinner" />
        </div>
      ) : workouts.length === 0 ? (
        <div className="empty-state-large">
          <Dumbbell size={64} />
          <h2>No workouts found</h2>
          <p>
            {statusFilter
              ? `No ${statusFilter.replace('_', ' ')} workouts. Try a different filter.`
              : 'Create your first workout to get started!'}
          </p>
          {!statusFilter && (
            <Link to="/workouts/new" className="btn btn-primary">
              <Plus size={18} /> Create Workout
            </Link>
          )}
        </div>
      ) : (
        <div className="workouts-grid">
          {workouts.map((w) => (
            <div
              key={w.id}
              className="workout-card"
              onClick={() => navigate(`/workouts/${w.id}`)}
            >
              <div className="workout-card-top">
                <span className={`status-badge status-${w.status}`}>
                  {statusIcons[w.status]} {w.status.replace('_', ' ')}
                </span>
                <div className="workout-card-actions">
                  <button
                    className="icon-btn"
                    onClick={(e) => {
                      e.stopPropagation();
                      navigate(`/workouts/${w.id}/edit`);
                    }}
                    title="Edit"
                  >
                    <Edit size={14} />
                  </button>
                  <button
                    className="icon-btn icon-btn-danger"
                    onClick={(e) => deleteWorkout(w.id, e)}
                    title="Delete"
                  >
                    <Trash2 size={14} />
                  </button>
                </div>
              </div>
              <h3 className="workout-card-title">{w.title}</h3>
              <div className="workout-card-meta">
                <span><Calendar size={14} /> {formatDate(w.scheduled_at)}</span>
                <span><Dumbbell size={14} /> {w.exercise_count} exercises</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
