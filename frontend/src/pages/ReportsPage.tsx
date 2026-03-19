import { useEffect, useState } from 'react';
import api from '../api';
import type { ProgressReport, WorkoutSummary } from '../types';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, LineChart, Line, AreaChart, Area
} from 'recharts';
import { TrendingUp, Calendar, Activity, Dumbbell } from 'lucide-react';

export default function ReportsPage() {
  const [summary, setSummary] = useState<WorkoutSummary | null>(null);
  const [progress, setProgress] = useState<ProgressReport | null>(null);
  const [days, setDays] = useState(30);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    Promise.all([
      api.get('/reports/summary'),
      api.get(`/reports/progress?days=${days}`),
    ])
      .then(([sumRes, progRes]) => {
        setSummary(sumRes.data);
        setProgress(progRes.data);
      })
      .finally(() => setLoading(false));
  }, [days]);

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner" />
        <p>Generating reports...</p>
      </div>
    );
  }

  const chartData = progress?.entries.map((e) => ({
    ...e,
    date: new Date(e.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
  })) || [];

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Progress Reports</h1>
          <p className="subtitle">Track your fitness journey over time</p>
        </div>
        <div className="period-selector">
          {[7, 30, 90, 180, 365].map((d) => (
            <button
              key={d}
              className={`filter-chip ${days === d ? 'active' : ''}`}
              onClick={() => setDays(d)}
            >
              {d <= 30 ? `${d}d` : `${Math.round(d / 30)}mo`}
            </button>
          ))}
        </div>
      </div>

      {/* Overview Cards */}
      <div className="report-stats">
        <div className="report-stat-card">
          <Activity size={24} />
          <div>
            <span className="report-stat-value">{progress?.total_workouts || 0}</span>
            <span className="report-stat-label">Workouts ({progress?.period})</span>
          </div>
        </div>
        <div className="report-stat-card">
          <TrendingUp size={24} />
          <div>
            <span className="report-stat-value">{progress?.avg_workouts_per_week || 0}</span>
            <span className="report-stat-label">Avg/Week</span>
          </div>
        </div>
        <div className="report-stat-card">
          <Calendar size={24} />
          <div>
            <span className="report-stat-value">{summary?.completed_workouts || 0}</span>
            <span className="report-stat-label">All-Time Completed</span>
          </div>
        </div>
        <div className="report-stat-card">
          <Dumbbell size={24} />
          <div>
            <span className="report-stat-value">
              {summary?.total_weight_lifted
                ? summary.total_weight_lifted >= 1000
                  ? `${(summary.total_weight_lifted / 1000).toFixed(1)}k`
                  : summary.total_weight_lifted.toFixed(0)
                : 0}
              <small> kg</small>
            </span>
            <span className="report-stat-label">Total Weight Lifted</span>
          </div>
        </div>
      </div>

      {chartData.length > 0 ? (
        <div className="charts-grid">
          {/* Workouts Per Week */}
          <div className="chart-card">
            <h3>Workouts Completed per Week</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                <XAxis dataKey="date" stroke="var(--text-muted)" fontSize={12} />
                <YAxis stroke="var(--text-muted)" fontSize={12} allowDecimals={false} />
                <Tooltip
                  contentStyle={{
                    background: 'var(--surface-elevated)',
                    border: '1px solid var(--border)',
                    borderRadius: '8px',
                    color: 'var(--text)',
                  }}
                />
                <Bar
                  dataKey="workouts_completed"
                  fill="url(#barGradient)"
                  radius={[6, 6, 0, 0]}
                  name="Workouts"
                />
                <defs>
                  <linearGradient id="barGradient" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="#6366f1" />
                    <stop offset="100%" stopColor="#8b5cf6" />
                  </linearGradient>
                </defs>
              </BarChart>
            </ResponsiveContainer>
          </div>

          {/* Volume Trend */}
          <div className="chart-card">
            <h3>Weekly Volume (Reps)</h3>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                <XAxis dataKey="date" stroke="var(--text-muted)" fontSize={12} />
                <YAxis stroke="var(--text-muted)" fontSize={12} />
                <Tooltip
                  contentStyle={{
                    background: 'var(--surface-elevated)',
                    border: '1px solid var(--border)',
                    borderRadius: '8px',
                    color: 'var(--text)',
                  }}
                />
                <defs>
                  <linearGradient id="areaGradient" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="#10b981" stopOpacity={0.4} />
                    <stop offset="100%" stopColor="#10b981" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <Area
                  type="monotone"
                  dataKey="total_reps"
                  stroke="#10b981"
                  strokeWidth={2}
                  fill="url(#areaGradient)"
                  name="Total Reps"
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>

          {/* Weight Trend */}
          <div className="chart-card full-width">
            <h3>Weight Lifted Trend (kg)</h3>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                <XAxis dataKey="date" stroke="var(--text-muted)" fontSize={12} />
                <YAxis stroke="var(--text-muted)" fontSize={12} />
                <Tooltip
                  contentStyle={{
                    background: 'var(--surface-elevated)',
                    border: '1px solid var(--border)',
                    borderRadius: '8px',
                    color: 'var(--text)',
                  }}
                />
                <Line
                  type="monotone"
                  dataKey="total_weight"
                  stroke="#f59e0b"
                  strokeWidth={3}
                  dot={{ r: 4, fill: '#f59e0b' }}
                  name="Weight (kg)"
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      ) : (
        <div className="empty-state-large">
          <TrendingUp size={64} />
          <h2>Not enough data yet</h2>
          <p>Complete some workouts to see your progress charts</p>
        </div>
      )}
    </div>
  );
}
