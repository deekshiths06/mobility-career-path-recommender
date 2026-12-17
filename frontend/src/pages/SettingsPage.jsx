import { useState } from 'react';
import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import StatusBanner from '../components/StatusBanner';
import { useAuth } from '../hooks/useAuth';
import { api } from '../services/api';
import { PROFILE_STORAGE_KEY } from '../utils/constants';
import { clearActivities, clearRecommendation, clearStored } from '../utils/storage';

function formatDate(value) {
  if (!value) return 'Not available';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? String(value) : date.toLocaleDateString('en-IN');
}

export default function SettingsPage() {
  const { user, updateUserType } = useAuth();
  const [confirming, setConfirming] = useState(false);
  const [clearing, setClearing] = useState(false);
  const [switchingType, setSwitchingType] = useState(false);
  const [status, setStatus] = useState(null);

  async function handleSwitchType() {
    if (!user || !updateUserType) return;
    const nextType = user.user_type === 'Student' ? 'Employee' : 'Student';
    if (!window.confirm(`Switch your profile type from ${user.user_type} to ${nextType}? Your saved details will be preserved.`)) return;
    setSwitchingType(true);
    setStatus(null);
    try {
      const updated = await updateUserType(nextType);
      setStatus({
        type: 'success',
        title: `Profile type updated to ${updated.user_type}`,
        message: 'Your account type was saved. Recommendations will refresh based on your updated profile type when you regenerate them.',
      });
    } catch (err) {
      setStatus({
        type: 'error',
        title: 'Could not switch profile type',
        message: err.message || 'The server could not update your profile type. Please try again.',
      });
    } finally {
      setSwitchingType(false);
    }
  }

  async function handleClearProfile() {
    if (!user) return;
    setClearing(true);
    setStatus(null);
    try {
      const response = await api.clearMyProfile();
      clearStored(PROFILE_STORAGE_KEY);
      clearRecommendation();
      clearActivities(user.id);
      setStatus({
        type: 'success',
        title: 'Career profile cleared',
        message: response?.message || 'Your saved profile, recommendations, and related activities were cleared. Your account is still active.',
      });
      setConfirming(false);
    } catch (err) {
      setStatus({
        type: 'error',
        title: 'We could not clear your profile',
        message: err.message || 'Please try again.',
      });
    } finally {
      setClearing(false);
    }
  }

  return (
    <div className="workspace-page simple-page">
      <div className="simple-page-head">
        <p className="eyebrow">Workspace</p>
        <h1>Settings</h1>
        <p>Review your account and manage the career information saved with it.</p>
      </div>

      {status && <StatusBanner type={status.type} title={status.title} message={status.message} />}

      <div className="simple-grid">
        <section className="card simple-card">
          <h2>Account details</h2>
          <div className="settings-list">
            <div className="settings-row">
              <span>Full name</span>
              <strong>{user?.full_name || 'Not available'}</strong>
            </div>
            <div className="settings-row">
              <span>Email address</span>
              <strong>{user?.email || 'Not available'}</strong>
            </div>
            <div className="settings-row">
              <span>Account type</span>
              <strong>{user?.user_type || 'Not available'}</strong>
            </div>
            <div className="settings-row">
              <span>Member since</span>
              <strong>{formatDate(user?.created_at)}</strong>
            </div>
          </div>
        </section>

        <section className="card simple-card">
          <h2>Profile and preferences</h2>
          <p className="muted">
            Education, employment, skills, sectors, target career, and learning budget are saved with your profile.
          </p>
          <div className="settings-list">
            <Link to="/profile" className="settings-row">
              <span>Edit career profile</span>
              <strong className="text-link">Open profile <Icon name="arrow-right" size={16} /></strong>
            </Link>
            <button type="button" className="settings-row settings-row-button" onClick={handleSwitchType} disabled={!user || switchingType || clearing}>
              <span>Profile type ({user?.user_type || 'Not set'})</span>
              <strong className="text-link">{switchingType ? 'Switching...' : `Switch to ${user?.user_type === 'Student' ? 'Employee' : 'Student'}`} <Icon name="arrow-right" size={16} /></strong>
            </button>
            <button type="button" className="settings-row settings-row-button" onClick={() => setConfirming(true)} disabled={!user || clearing}>
              <span>Clear career profile</span>
              <strong className="text-link text-link-danger">Clear saved profile <Icon name="arrow-right" size={16} /></strong>
            </button>
          </div>
          <p className="auth-hint">Switching profile type keeps your account and saved profile details. You can also switch from the Profile page.</p>
        </section>
      </div>

      {confirming && (
        <div className="modal-backdrop" onMouseDown={(event) => {
          if (event.target === event.currentTarget && !clearing) setConfirming(false);
        }}>
          <div className="modal-card" role="dialog" aria-modal="true" aria-labelledby="clear-profile-title">
            <span className="modal-icon"><Icon name="alert" size={24} /></span>
            <h2 id="clear-profile-title">Clear your career profile?</h2>
            <p>
              This removes your saved education or employment details, skills, target career, recommendations,
              and related learning progress from this workspace. Your account and login details stay active.
            </p>
            <p className="muted">You can build a new profile any time after clearing it.</p>
            <div className="modal-actions">
              <button type="button" className="btn btn-secondary" onClick={() => setConfirming(false)} disabled={clearing}>
                Cancel
              </button>
              <button type="button" className="btn btn-danger" onClick={handleClearProfile} disabled={clearing}>
                {clearing ? <><span className="spinner" aria-hidden="true" /> Clearing...</> : 'Clear profile'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
