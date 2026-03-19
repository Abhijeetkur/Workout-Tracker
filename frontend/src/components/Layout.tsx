import { Outlet, Link, useLocation } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import {
  LayoutDashboard, Dumbbell, BarChart3,
  LogOut, Menu, X
} from 'lucide-react';
import { useState } from 'react';

export default function Layout() {
  const { user, logout } = useAuth();
  const location = useLocation();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const navItems = [
    { path: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { path: '/workouts', label: 'Workouts', icon: Dumbbell },
    { path: '/reports', label: 'Reports', icon: BarChart3 },
  ];

  return (
    <div className="layout">
      {/* Mobile Header */}
      <div className="mobile-header">
        <div className="logo">
          <Dumbbell size={24} className="text-primary" />
          <span>Tracker</span>
        </div>
        <button
          className="icon-btn"
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
        >
          {mobileMenuOpen ? <X size={24} /> : <Menu size={24} />}
        </button>
      </div>

      {/* Sidebar Navigation */}
      <nav className={`sidebar ${mobileMenuOpen ? 'open' : ''}`}>
        <div className="sidebar-header desktop-only">
          <div className="logo">
            <Dumbbell size={28} className="text-primary" />
            <span>Workout<span className="text-primary">Tracker</span></span>
          </div>
        </div>

        <div className="sidebar-nav">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = location.pathname.startsWith(item.path);
            return (
              <Link
                key={item.path}
                to={item.path}
                className={`nav-item ${active ? 'active' : ''}`}
                onClick={() => setMobileMenuOpen(false)}
              >
                <Icon size={20} />
                <span>{item.label}</span>
              </Link>
            );
          })}
        </div>

        <div className="sidebar-footer">
          <div className="user-profile">
            <div className="avatar">
              {user?.username.charAt(0).toUpperCase() || 'U'}
            </div>
            <div className="user-info">
              <span className="username">{user?.username}</span>
              <span className="email">{user?.email}</span>
            </div>
          </div>
          <button className="nav-item logout-btn" onClick={logout}>
            <LogOut size={20} />
            <span>Logout</span>
          </button>
        </div>
      </nav>

      {/* Main Content Area */}
      <main className="main-content">
        <div className="content-container">
          <Outlet />
        </div>
      </main>

      {/* Mobile Overlay */}
      {mobileMenuOpen && (
        <div className="mobile-overlay" onClick={() => setMobileMenuOpen(false)} />
      )}
    </div>
  );
}
