import { useEffect, useState } from 'react';
import { Link, Outlet, useLocation } from 'react-router-dom';
import Icon from './Icon';

const navItems = [
  { to: '/', label: 'Home' },
  { to: '/#features', label: 'Features' },
  { to: '/#how-it-works', label: 'How It Works' },
  { to: '/#about', label: 'About' },
];

function isActiveRoute(item, location) {
  if (item.to.includes('#')) {
    return location.pathname === '/' && location.hash === item.to.slice(1);
  }
  if (item.to === '/') return location.pathname === '/' && !location.hash;
  return location.pathname === item.to;
}

export default function Layout() {
  const location = useLocation();
  const [menuState, setMenuState] = useState({ open: false, key: location.key });
  const menuOpen = menuState.open && menuState.key === location.key;

  useEffect(() => {
    if (!location.hash) {
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return undefined;
    }
    const target = document.getElementById(location.hash.replace(/^#/, ''));
    if (!target) return undefined;
    const frame = requestAnimationFrame(() => target.scrollIntoView({ behavior: 'smooth', block: 'start' }));
    return () => cancelAnimationFrame(frame);
  }, [location.pathname, location.hash, location.key]);

  return (
    <div className="app-shell public-shell">
      <header className="site-header public-header">
        <div className="container header-inner">
          <Link to="/" className="brand" aria-label="Intelligent Career Mobility and Skill Development System home">
            <span className="brand-mark"><Icon name="sparkles" size={22} /></span>
            <span className="brand-copy">
              <span className="brand-text">Intelligent Career Mobility</span>
              <span className="brand-caption">&amp; Skill Development System</span>
            </span>
          </Link>

          <nav className={`nav${menuOpen ? ' open' : ''}`} aria-label="Primary">
            {navItems.map((item) => (
              <Link
                key={item.to}
                to={item.to}
                className={`nav-link${isActiveRoute(item, location) ? ' active' : ''}`}
                onClick={() => setMenuState({ open: false, key: location.key })}
              >
                {item.label}
              </Link>
            ))}
          </nav>

          <button
            type="button"
            className="nav-toggle"
            aria-label={menuOpen ? 'Close navigation' : 'Open navigation'}
            aria-expanded={menuOpen}
            onClick={() => setMenuState((current) => ({
              open: !(current.open && current.key === location.key),
              key: location.key,
            }))}
          >
            <Icon name={menuOpen ? 'x-circle' : 'menu'} size={22} />
          </button>

          <div className="auth-nav">
            <Link to="/login" className="btn btn-secondary btn-small">Login</Link>
            <Link to="/register" className="btn btn-primary btn-small">
              Get started <Icon name="arrow-right" size={16} />
            </Link>
          </div>
        </div>
      </header>

      <main className="main-content">
        <Outlet />
      </main>

      <footer className="site-footer">
        <div className="container footer-inner">
          <div className="footer-brand">
            <span className="footer-mark"><Icon name="sparkles" size={20} /></span>
            <strong>Intelligent Career Mobility &amp; Skill Development System</strong>
            <p>
              Career guidance for Indian students and employees with eligibility analysis, pathway discovery,
              skill-gap insights, and learning recommendations from the existing project engine.
            </p>
          </div>
          <div className="footer-column">
            <strong>Explore</strong>
            <Link to="/#features">Features</Link>
            <Link to="/#how-it-works">How It Works</Link>
            <Link to="/#about">About</Link>
            <Link to="/careers">Explore careers</Link>
          </div>
          <div className="footer-column">
            <strong>Get started</strong>
            <Link to="/register">Create an account</Link>
            <Link to="/login">Log in</Link>
            <Link to="/register">Get Started</Link>
          </div>
          <p className="footer-note">Designed for Indian education and employment journeys with explainable, data-driven guidance.</p>
        </div>
      </footer>
    </div>
  );
}
