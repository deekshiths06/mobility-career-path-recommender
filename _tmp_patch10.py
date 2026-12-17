from pathlib import Path
p=Path('frontend/src/pages/SettingsPage.jsx')
s=p.read_text(encoding='utf-8')
old = """import { useState } from 'react';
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
  const { user } = useAuth();
  const [confirming, setConfirming] = useState(false);
  const [clearing, setClearing] = useState(false);
  const [status, setStatus] = useState(null);"""
new = """import { useState } from 'react';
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
  const [status, setStatus] = useState(null);"""
if old not in s:
    print('NOT FOUND')
else:
    s=s.replace(old,new,1)
    old2 = """  async function handleClearProfile() {"""
    new2 = """  async function handleSwitchType() {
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

  async function handleClearProfile() {"""
    assert old2 in s
    s=s.replace(old2,new2,1)
    old3 = """            <Link to="/select-user" className="settings-row">
              <span>Change profile type</span>
              <strong className="text-link">Choose type <Icon name="arrow-right" size={16} /></strong>
            </Link>"""
    new3 = """            <button type="button" className="settings-row settings-row-button" onClick={handleSwitchType} disabled={!user || switchingType || clearing}>
              <span>Profile type ({user?.user_type || 'Not set'})</span>
              <strong className="text-link">{switchingType ? 'Switching...' : `Switch to ${user?.user_type === 'Student' ? 'Employee' : 'Student'}`} <Icon name="arrow-right" size={16} /></strong>
            </button>"""
    if old3 not in s:
        print('NOT FOUND 3')
    else:
        s=s.replace(old3,new3,1)
        old4 = """          <p className="auth-hint">Your account type stays linked to your registration and cannot be changed here.</p>"""
        new4 = """          <p className="auth-hint">Switching profile type keeps your account and saved profile details. You can also switch from the Profile page.</p>"""
        if old4 in s:
            s=s.replace(old4,new4,1)
        p.write_text(s, encoding='utf-8')
        print('ok')
