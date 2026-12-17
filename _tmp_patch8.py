from pathlib import Path
p=Path('frontend/src/pages/RegisterPage.jsx')
p.write_text(r"""import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion, useReducedMotion } from 'motion/react';
import Icon from '../components/Icon';
import StatusBanner from '../components/StatusBanner';
import AuthStudentVisual from '../components/AuthStudentVisual';
import { useAuth } from '../hooks/useAuth';
import { EMAIL_PATTERN, USER_TYPES } from '../utils/constants';

function validate(values) {
  const errors = {};
  if (!values.fullName.trim()) errors.fullName = 'Full name is required.';
  else if (values.fullName.trim().length < 2) errors.fullName = 'Enter at least 2 characters.';
  if (!values.email.trim()) errors.email = 'Email is required.';
  else if (!EMAIL_PATTERN.test(values.email.trim())) errors.email = 'Enter a valid email address.';
  if (!values.password) errors.password = 'Password is required.';
  else if (values.password.length < 8) errors.password = 'Use at least 8 characters.';
  if (!values.confirmPassword) errors.confirmPassword = 'Confirm your password.';
  else if (values.password !== values.confirmPassword) errors.confirmPassword = 'Passwords do not match.';
  if (!USER_TYPES.includes(values.userType)) errors.userType = 'Choose Student or Employee.';
  return errors;
}

function RegisterVisual() {
  const points = [
    'Secure password handling and protected pages',
    'Choose the Student or Employee workflow',
    'No change to the existing recommendation engine',
  ];
  return (
    <aside className="auth-showcase auth-showcase-student">
      <div className="auth-showcase-copy">
        <p className="eyebrow">Build your future</p>
        <h1>Your Next Opportunity Starts Here.</h1>
        <p className="lead">Create your account and turn your education, skills, and ambition into a clear, personalized career pathway.</p>
        <ul className="auth-points">
          {points.map((p) => <li key={p}><Icon name="check-circle" size={19} /> {p}</li>)}
        </ul>
      </div>
      <div className="auth-showcase-visual">
        <AuthStudentVisual />
      </div>
      <Link to="/" className="auth-back"><Icon name="arrow-left" size={16} /> Back to home</Link>
    </aside>
  );
}

export default function RegisterPage() {
  const navigate = useNavigate();
  const { register } = useAuth();
  const reduce = useReducedMotion();
  const [form, setForm] = useState({ fullName: '', email: '', password: '', confirmPassword: '', userType: '' });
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
      await register({
        full_name: form.fullName.trim(),
        email: form.email.trim(),
        password: form.password,
        confirm_password: form.confirmPassword,
        user_type: form.userType,
      });
      navigate('/login', { replace: true, state: { registered: true, email: form.email.trim() } });
    } catch (err) {
      setError(err.message || 'Unable to create your account. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="page auth-page auth-page-student">
      <div className="container auth-layout">
        <RegisterVisual />
        <section className="auth-panel">
          <motion.div className="card auth-card" initial={reduce ? false : { opacity: 0, y: 18 }} animate={reduce ? undefined : { opacity: 1, y: 0 }} transition={{ duration: 0.45, ease: [0.22, 1, 0.36, 1] }}>
            <span className="auth-badge"><Icon name="user" size={24} /></span>
            <div>
              <h2>Create account</h2>
              <p className="muted">All fields are required to continue.</p>
            </div>
            <StatusBanner type="error" title={error ? 'Registration failed' : ''} message={error} />

            <form className="auth-form" onSubmit={handleSubmit} noValidate>
              <div className={`field${errors.fullName ? ' field-invalid' : ''}`}>
                <label htmlFor="register-name">Full name <span className="required">*</span></label>
                <div className="input-with-icon">
                  <Icon name="user" size={18} />
                  <input id="register-name" name="fullName" type="text" autoComplete="name" placeholder="Your full name" value={form.fullName} onChange={handleChange} disabled={submitting} aria-invalid={Boolean(errors.fullName)} aria-describedby={errors.fullName ? 'register-name-error' : undefined} />
                </div>
                {errors.fullName && <span className="field-error" id="register-name-error" role="alert">{errors.fullName}</span>}
              </div>

              <div className={`field${errors.email ? ' field-invalid' : ''}`}>
                <label htmlFor="register-email">Email address <span className="required">*</span></label>
                <div className="input-with-icon">
                  <Icon name="mail" size={18} />
                  <input id="register-email" name="email" type="email" autoComplete="email" placeholder="you@example.com" value={form.email} onChange={handleChange} disabled={submitting} aria-invalid={Boolean(errors.email)} aria-describedby={errors.email ? 'register-email-error' : undefined} />
                </div>
                {errors.email && <span className="field-error" id="register-email-error" role="alert">{errors.email}</span>}
              </div>

              <div className="form-grid">
                <div className={`field${errors.password ? ' field-invalid' : ''}`}>
                  <label htmlFor="register-password">Password <span className="required">*</span></label>
                  <div className="input-with-icon">
                    <Icon name="lock" size={18} />
                    <input id="register-password" name="password" type={showPassword ? 'text' : 'password'} autoComplete="new-password" placeholder="At least 8 characters" value={form.password} onChange={handleChange} disabled={submitting} aria-invalid={Boolean(errors.password)} aria-describedby={errors.password ? 'register-password-error' : undefined} />
                    <button type="button" className="password-toggle" onClick={() => setShowPassword((visible) => !visible)} aria-label={showPassword ? 'Hide password' : 'Show password'} aria-pressed={showPassword} disabled={submitting}>
                      <Icon name={showPassword ? 'eye-off' : 'eye'} size={18} />
                    </button>
                  </div>
                  {errors.password && <span className="field-error" id="register-password-error" role="alert">{errors.password}</span>}
                </div>

                <div className={`field${errors.confirmPassword ? ' field-invalid' : ''}`}>
                  <label htmlFor="register-confirm">Confirm password <span className="required">*</span></label>
                  <div className="input-with-icon">
                    <Icon name="lock" size={18} />
                    <input id="register-confirm" name="confirmPassword" type={showPassword ? 'text' : 'password'} autoComplete="new-password" placeholder="Repeat your password" value={form.confirmPassword} onChange={handleChange} disabled={submitting} aria-invalid={Boolean(errors.confirmPassword)} aria-describedby={errors.confirmPassword ? 'register-confirm-error' : undefined} />
                    <button type="button" className="password-toggle" onClick={() => setShowPassword((visible) => !visible)} aria-label={showPassword ? 'Hide password' : 'Show password'} aria-pressed={showPassword} disabled={submitting}>
                      <Icon name={showPassword ? 'eye-off' : 'eye'} size={18} />
                    </button>
                  </div>
                  {errors.confirmPassword && <span className="field-error" id="register-confirm-error" role="alert">{errors.confirmPassword}</span>}
                </div>
              </div>
              <p className="auth-hint">Use at least 8 characters for your password.</p>

              <fieldset className={`field${errors.userType ? ' field-invalid' : ''}`}>
                <legend>I am a <span className="required">*</span></legend>
                <div className="user-type-grid">
                  {USER_TYPES.map((type) => (
                    <label key={type} className={`user-type-card${form.userType === type ? ' selected' : ''}`}>
                      <input type="radio" name="userType" value={type} checked={form.userType === type} onChange={handleChange} disabled={submitting} />
                      <span className="user-type-icon"><Icon name={type === 'Student' ? 'graduation-cap' : 'briefcase'} size={20} /></span>
                      <span>
                        <strong>{type}</strong>
                        <small>{type === 'Student' ? 'Planning my next step' : 'Growing in my career'}</small>
                      </span>
                    </label>
                  ))}
                </div>
                {errors.userType && <span className="field-error" role="alert">{errors.userType}</span>}
              </fieldset>

              <button className="btn btn-primary btn-block" type="submit" disabled={submitting}>
                {submitting ? <><span className="spinner" aria-hidden="true" /> Creating account...</> : <>Create account <Icon name="arrow-right" size={17} /></>}
              </button>
            </form>

            <p className="auth-switch">Already registered? <Link to="/login">Log in</Link></p>
          </motion.div>
        </section>
      </div>
    </div>
  );
}
""", encoding='utf-8')
print('ok')
