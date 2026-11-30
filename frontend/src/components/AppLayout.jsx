import { useEffect, useState } from 'react';
import { Link, Outlet, useLocation, useNavigate } from 'react-router-dom';
import Icon from './Icon';
import { useAuth } from '../hooks/useAuth';

const NAV_ITEMS = [
  { label: 'Overview', to: '/dashboard', icon: 'chart' },
  { label: 'My Profile', to: '/profile', icon: 'user' },
  { label: 'Career Recommendations', to: '/dashboard#recommendations', icon: 'sparkles' },
  { label: 'Career Pathway', to: '/dashboard#pathway', icon: 'route' },
  { label: 'Skill Gap Analysis', to: '/dashboard#skill-gap', icon: 'puzzle' },
  { label: 'Learning Resources', to: '/dashboard#learning', icon: 'book-open' },
  { label: 'Training Planner', to: '/dashboard#training', icon: 'wallet' },
  { label: 'My Progress', to: '/progress', icon: 'trending-up' },
  { label: 'Settings', to: '/settings', icon: 'settings' },
  { label: 'Logout', action: 'logout', icon: 'logout' },
];

function initialsFor(name) {
  return String(name || 'CM')
    .trim()
    .split(/\s+/)
    .slice(0, 2)
    .map((part) => part[0] || '')
    .join('')
    .toUpperCase();
}

function isActive(item, location) {
  if (!item.to) return false;
  const hash = item.to.includes('#') ? `#${item.to.split('#')[1]}` : '';
  if (hash) return location.pathname === '/dashboard' && location.hash === hash;
  if (item.to === '/dashboard') return location.pathname === '/dashboard' && !location.hash;
  if (item.to === '/profile') {
    return ['/profile', '/select-user', '/student', '/employee'].includes(location.pathname);
  }
  return location.pathname === item.to;
}

export default function AppLayout() {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [sidebarState, setSidebarState] = useState({ open: false, key: location.key });
  const sidebarOpen = sidebarState.open && sidebarState.key === location.key;

  useEffect(() => {
    if (!location.hash) window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [location.pathname, location.hash]);

  const activeItem = NAV_ITEMS.find((item) => isActive(item, location));
  const accountType = user?.user_type || 'Member';
  const closeSidebar = () => setSidebarState({ open: false, key: location.key });

  const handleLogout = async () => {
    closeSidebar();
    await logout();
    navigate('/', { replace: true });
  };

  return (
    <div className="app-workspace">
      {sidebarOpen && (
        <button
          type="button"
          className="sidebar-scrim"
          aria-label="Close navigation"
          onClick={closeSidebar}
        />
      )}

      <aside className={`workspace-sidebar${sidebarOpen ? ' open' : ''}`}>
        <Link to="/dashboard" className="workspace-brand" aria-label="Career Mobility dashboard">
          <span className="workspace-brand-mark"><Icon name="sparkles" size={21} /></span>
          <span>
            <strong>Career Mobility</strong>
            <small>Guidance workspace</small>
          </span>
        </Link>

        <div className="workspace-profile-chip">
          <span className="workspace-avatar" aria-hidden="true">{initialsFor(user?.full_name)}</span>
          <span>
            <strong>{user?.full_name || 'Your account'}</strong>
            <small>{accountType} account</small>
          </span>
        </div>

        <nav className="workspace-nav" aria-label="Workspace navigation">
          <p className="workspace-nav-label">Workspace</p>
          {NAV_ITEMS.map((item) => {
            if (item.action === 'logout') {
              return (
                <button
                  key={item.label}
                  type="button"
                  className="workspace-nav-link workspace-nav-logout"
                  onClick={handleLogout}
                >
                  <Icon name={item.icon} size={18} />
                  <span>{item.label}</span>
                </button>
              );
            }
            const active = isActive(item, location);
            return (
              <Link
                key={item.label}
                to={item.to}
                className={`workspace-nav-link${active ? ' active' : ''}`}
                aria-current={active ? 'page' : undefined}
                onClick={closeSidebar}
              >
                <Icon name={item.icon} size={18} />
                <span>{item.label}</span>
              </Link>
            );
          })}
        </nav>

        <div className="workspace-sidebar-foot">
          <Link to="/select-user" className="workspace-secondary-link" onClick={closeSidebar}>
            <Icon name="clipboard" size={18} /> Update profile type
          </Link>
          <p>Profile &middot; Fit checks &middot; Career pathway &middot; Verified learning</p>
        </div>
      </aside>

      <div className="workspace-main">
        <header className="workspace-topbar">
          <button
            type="button"
            className="workspace-menu-btn"
            aria-label={sidebarOpen ? 'Close navigation' : 'Open navigation'}
            aria-expanded={sidebarOpen}
            onClick={() => setSidebarState((current) => ({
              open: !(current.open && current.key === location.key),
              key: location.key,
            }))}
          >
            <Icon name={sidebarOpen ? 'x-circle' : 'menu'} size={22} />
          </button>
          <div className="workspace-breadcrumb">
            <span>Workspace</span>
            <Icon name="chevron-right" size={15} />
            <strong>{activeItem?.label || 'Overview'}</strong>
          </div>
          <div className="workspace-topbar-actions">
            <span className="workspace-topbar-type">
              <Icon name={accountType === 'Student' ? 'graduation-cap' : 'briefcase'} size={16} />
              {accountType}
            </span>
            <span className="workspace-topbar-name">{user?.full_name || 'Your account'}</span>
            <Link to="/profile" className="btn btn-primary btn-small">
              <Icon name="user" size={16} /> My profile
            </Link>
          </div>
        </header>

        <main className="workspace-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
