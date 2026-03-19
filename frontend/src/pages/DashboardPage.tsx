import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import api from '../api';
import { useAuth } from '../AuthContext';
import type { WorkoutSummary, WorkoutListItem } from '../types';
import {
  Activity, TrendingUp, Dumbbell, Target,
  Calendar, Plus, ChevronRight, Flame, Award,
  Clock
} from 'lucide-react';

export default function DashboardPage() {
  const { user } = useAuth();
  const [summary, setSummary] = useState<WorkoutSummary | null>(null);
  const [recentWorkouts, setRecentWorkouts] = useState<WorkoutListItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      api.get('/reports/summary'),
      api.get('/workouts'),
    ])
      .then(([sumRes, wkRes]) => {
        setSummary(sumRes.data);
        setRecentWorkouts(wkRes.data.slice(0, 5));
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner" />
        <p>Loading dashboard...</p>
      </div>
    );
  }

  const statusColors: Record<string, string> = {
    pending: 'var(--warning)',
    in_progress: 'var(--info)',
    completed: 'var(--success)',
    cancelled: 'var(--danger)',
  };

  const formatDate = (date: string | null) => {
    if (!date) return 'Not scheduled';
    return new Date(date).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  return (
    <div className="dashboard">
      <div className="page-header">
        <div>
          <h1>
            Welcome back, <span className="gradient-text">{user?.username}</span>
          </h1>
          <p className="subtitle">Here's your fitness overview</p>
        </div>
        <Link to="/workouts/new" className="btn btn-primary">
          <Plus size={18} />
          New Workout
        </Link>
      </div>

      {/* Stats Grid */}
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon" style={{ background: 'linear-gradient(135deg, #6366f1, #8b5cf6)' }}>
            <Activity size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-value">{summary?.total_workouts || 0}</span>
            <span className="stat-label">Total Workouts</span>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: 'linear-gradient(135deg, #10b981, #059669)' }}>
            <Award size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-value">{summary?.completed_workouts || 0}</span>
            <span className="stat-label">Completed</span>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: 'linear-gradient(135deg, #f59e0b, #d97706)' }}>
            <Flame size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-value">{summary?.total_sets || 0}</span>
            <span className="stat-label">Total Sets</span>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon" style={{ background: 'linear-gradient(135deg, #ef4444, #dc2626)' }}>
            <TrendingUp size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-value">
              {summary?.total_weight_lifted
                ? summary.total_weight_lifted >= 1000
                  ? `${(summary.total_weight_lifted / 1000).toFixed(1)}k`
                  : summary.total_weight_lifted.toFixed(0)
                : 0}
            </span>
            <span className="stat-label">Weight Lifted (kg)</span>
          </div>
        </div>
      </div>

      <div className="dashboard-grid">
        {/* Recent Workouts */}
        <div className="card">
          <div className="card-header">
            <h2><Calendar size={20} /> Recent Workouts</h2>
            <Link to="/workouts" className="link-subtle">
              View all <ChevronRight size={16} />
            </Link>
          </div>
          <div className="card-body">
            {recentWorkouts.length === 0 ? (
              <div className="empty-state">
                <Dumbbell size={48} />
                <p>No workouts yet</p>
                <Link to="/workouts/new" className="btn btn-primary btn-sm">
                  Create your first workout
                </Link>
              </div>
            ) : (
              <div className="workout-list-mini">
                {recentWorkouts.map((w) => (
                  <Link key={w.id} to={`/workouts/${w.id}`} className="workout-item-mini">
                    <div className="workout-item-left">
                      <div
                        className="status-dot"
                        style={{ background: statusColors[w.status] || 'var(--text-muted)' }}
                      />
                      <div>
                        <span className="workout-title">{w.title}</span>
                        <span className="workout-meta">
                          <Clock size={12} /> {formatDate(w.scheduled_at || w.created_at)}
                          &nbsp;·&nbsp;{w.exercise_count} exercises
                        </span>
                      </div>
                    </div>
                    <ChevronRight size={16} className="chevron" />
                  </Link>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Quick Stats */}
        <div className="card">
          <div className="card-header">
            <h2><Target size={20} /> Training Insights</h2>
          </div>
          <div className="card-body">
            <div className="insight-list">
              <div className="insight-item">
                <span className="insight-label">Total Exercises</span>
                <span className="insight-value">{summary?.total_exercises_performed || 0}</span>
              </div>
              <div className="insight-item">
                <span className="insight-label">Total Reps</span>
                <span className="insight-value">{summary?.total_reps || 0}</span>
              </div>
              <div className="insight-item">
                <span className="insight-label">Pending Workouts</span>
                <span className="insight-value">{summary?.pending_workouts || 0}</span>
              </div>
              <div className="insight-item">
                <span className="insight-label">Favourite Category</span>
                <span className="insight-value badge">
                  {summary?.most_used_category || '—'}
                </span>
              </div>
              <div className="insight-item">
                <span className="insight-label">Most Trained Muscle</span>
                <span className="insight-value badge">
                  {summary?.most_trained_muscle?.replace('_', ' ') || '—'}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
