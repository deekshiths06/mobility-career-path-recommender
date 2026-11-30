import { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import Icon from '../components/Icon';
import RemoteImage from '../components/RemoteImage';
import StatusBanner from '../components/StatusBanner';
import { useAuth } from '../hooks/useAuth';
import { EMAIL_PATTERN } from '../utils/constants';

function validate(values) {
  const errors = {};
  if (!values.email.trim()) {
    errors.email = 'Email is required.';
  } else if (!EMAIL_PATTERN.test(values.email.trim())) {
    errors.email = 'Enter a valid email address.';
  }
  if (!values.password) {
    errors.password = 'Password is required.';
  }
  return errors;
}

export default function LoginPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const { login } = useAuth();
  const quickProfileNotice = location.state?.quickProfileNotice;
  const [form, setForm] = useState({ email: location.state?.email || '', password: '' });
  const [errors, setErrors] = useState({});
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [showPassword, setShowPassword] = useState(false);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
    setErrors((current) => ({ ...current, [name]: '' }));
    setError('');
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    const nextErrors = validate(form);
    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) return;

    setSubmitting(true);
    setError('');
    try {
      await login(form.email.trim(), form.password);
      navigate('/dashboard', { replace: true });
    } catch (err) {
      setError(err.message || 'Unable to log in. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="page auth-page">
      <div className="container auth-layout">
        <aside className="auth-showcase">
          <div className="auth-showcase-copy">
            <p className="eyebrow">Welcome back</p>
            <h1>Continue your career path</h1>
            <p className="lead">
              Sign in to revisit your saved profile, regenerate recommendations, and keep moving toward your target role.
            </p>
            <ul className="auth-points">
              <li><Icon name="check-circle" size={19} /> Your saved profile follows you across sessions</li>
              <li><Icon name="check-circle" size={19} /> Student and Employee workspaces stay distinct</li>
              <li><Icon name="check-circle" size={19} /> Recommendations stay linked to your profile</li>
            </ul>
          </div>
          <div className="auth-image-frame">
            <RemoteImage
              src="/images/career-professionals.jpg"
              fallback="/images/career-hero.jpg"
              alt="Indian professionals collaborating on career growth at work"
            />
            <span className="auth-image-caption"><Icon name="sparkles" size={16} /> Your workspace is waiting</span>
          </div>
          <Link to="/" className="auth-back"><Icon name="arrow-left" size={16} /> Back to home</Link>
        </aside>

        <section className="auth-panel">
          <div className="card auth-card">
            <span className="auth-badge"><Icon name="lock" size={24} /></span>
            <div>
              <h2>Log in</h2>
              <p className="muted">Use the email and password you registered with.</p>
            </div>

            <StatusBanner
              type="success"
              title={location.state?.registered ? 'Account created' : ''}
              message={location.state?.registered ? 'Your account is ready. Log in to continue.' : ''}
            />
            <StatusBanner
              type="info"
              title={quickProfileNotice ? 'Save your guest results' : ''}
              message={quickProfileNotice || ''}
            />
            <StatusBanner type="error" title={error ? 'Login failed' : ''} message={error} />

            <form className="auth-form" onSubmit={handleSubmit} noValidate>
              <div className={`field${errors.email ? ' field-invalid' : ''}`}>
                <label htmlFor="login-email">Email address <span className="required">*</span></label>
                <div className="input-with-icon">
                  <Icon name="mail" size={18} />
                  <input
                    id="login-email"
                    name="email"
                    type="email"
                    autoComplete="email"
                    placeholder="you@example.com"
                    value={form.email}
                    onChange={handleChange}
                    disabled={submitting}
                    aria-invalid={Boolean(errors.email)}
                    aria-describedby={errors.email ? 'login-email-error' : undefined}
                  />
                </div>
                {errors.email && <span className="field-error" id="login-email-error" role="alert">{errors.email}</span>}
              </div>

              <div className={`field${errors.password ? ' field-invalid' : ''}`}>
                <label htmlFor="login-password">Password <span className="required">*</span></label>
                <div className="input-with-icon">
                  <Icon name="lock" size={18} />
                  <input
                    id="login-password"
                    name="password"
                    type={showPassword ? 'text' : 'password'}
                    autoComplete="current-password"
                    placeholder="Enter your password"
                    value={form.password}
                    onChange={handleChange}
                    disabled={submitting}
                    aria-invalid={Boolean(errors.password)}
                    aria-describedby={errors.password ? 'login-password-error' : undefined}
                  />
                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowPassword((visible) => !visible)}
                    aria-label={showPassword ? 'Hide password' : 'Show password'}
                    aria-pressed={showPassword}
                    disabled={submitting}
                  >
                    <Icon name={showPassword ? 'eye-off' : 'eye'} size={18} />
                  </button>
                </div>
                {errors.password && <span className="field-error" id="login-password-error" role="alert">{errors.password}</span>}
              </div>

              <button className="btn btn-primary btn-block" type="submit" disabled={submitting}>
                {submitting ? <><span className="spinner" aria-hidden="true" /> Signing in...</> : <>Log in <Icon name="arrow-right" size={17} /></>}
              </button>
            </form>

            <p className="auth-switch">
              Don&apos;t have an account? <Link to="/register">Register</Link>
            </p>
          </div>
        </section>
      </div>
    </div>
  );
}
