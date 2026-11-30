import { useCallback, useEffect, useMemo, useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import Icon from '../components/Icon';
import LoadingState from '../components/LoadingState';
import StatusBanner from '../components/StatusBanner';
import { useAuth } from '../hooks/useAuth';
import { api } from '../services/api';
import {
  loadProfile,
  loadRecommendation,
  loadRecommendationDate,
  recommendationMatchesProfile,
  saveRecommendation,
} from '../utils/storage';
import OverviewSection from '../components/dashboard/OverviewSection';
import RecommendationsSection from '../components/dashboard/RecommendationsSection';
import PathwaySection from '../components/dashboard/PathwaySection';
import SkillGapSection from '../components/dashboard/SkillGapSection';
import LearningSection from '../components/dashboard/LearningSection';
import TrainingSection from '../components/dashboard/TrainingSection';
import { asObject, firstName, hasText, sectionFromHash, textOr } from '../components/dashboard/dashboardUtils';

function validStoredProfile() {
  const saved = loadProfile();
  return saved && typeof saved === 'object' && hasText(saved.target_career) ? saved : null;
}

function validStoredRecommendation(profile) {
  const saved = loadRecommendation();
  if (!saved || typeof saved !== 'object' || Object.keys(saved).length === 0) return null;
  return recommendationMatchesProfile(profile) ? saved : null;
}

async function fetchRecommendations(profile, user) {
  if (user) {
    try {
      return await api.saveMyRecommendations();
    } catch {
      return api.recommend(profile);
    }
  }
  return api.recommend(profile);
}

function EmptyDashboard({ user }) {
  const startPath = user ? '/profile' : '/quick-profile';
  const typePath = user ? '/select-user' : '/register';
  return (
    <div className="card dashboard-empty">
      <span className="empty-icon"><Icon name="compass" size={36} /></span>
      <p className="eyebrow">Your workspace is ready</p>
      <h1>Welcome, {user ? firstName(user?.full_name) : 'there'}</h1>
      <p className="lead">
        Complete your {user?.user_type || 'student or employee'} profile to see the career fit, learning route,
        skills to focus on, and Training Planner that match your goals.
      </p>
      <div className="hero-actions">
        <Link to={startPath} className="btn btn-primary">Complete your profile <Icon name="arrow-right" size={17} /></Link>
        <Link to={typePath} className="btn btn-secondary"><Icon name="clipboard" size={16} /> {user ? 'Review profile type' : 'Create an account'}</Link>
      </div>
    </div>
  );
}

export default function DashboardPage() {
  const { user } = useAuth();
  const location = useLocation();
  const initial = useMemo(() => {
    const profile = validStoredProfile();
    return { profile, result: validStoredRecommendation(profile) };
  }, []);

  const [profile] = useState(initial.profile);
  const [result, setResult] = useState(initial.result);
  const [loading, setLoading] = useState(Boolean(initial.profile) && !initial.result);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState('');

  const runRecommendations = useCallback(async (silent = false) => {
    if (!profile) return;
    if (silent) setRefreshing(true);
    else setLoading(true);
    setError('');
    try {
      const data = await fetchRecommendations(profile, user);
      setResult(data);
      saveRecommendation(data, profile);
    } catch (err) {
      setError(err.message || 'We could not load your recommendations. Please try again.');
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, [profile, user]);

  useEffect(() => {
    if (!profile) return undefined;
    let active = true;
    fetchRecommendations(profile, user)
      .then((data) => {
        if (!active) return;
        setResult(data);
        saveRecommendation(data, profile);
      })
      .catch((err) => {
        if (active) setError(err.message || 'We could not load your recommendations. Please try again.');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => { active = false; };
  }, [profile, user]);

  const section = sectionFromHash(location.hash);
  useEffect(() => {
    if (!section) return undefined;
    const frame = requestAnimationFrame(() => {
      document.getElementById(section)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    return () => cancelAnimationFrame(frame);
  }, [section, result]);

  const recommendation = asObject(result);
  const hasResult = Object.keys(recommendation).length > 0;
  const busy = loading || refreshing;
  const basePath = user ? '/dashboard' : '/results';
  const editPath = user ? '/profile' : '/quick-profile';
  const target = textOr(profile?.custom_target_career || profile?.target_career || recommendation.career, 'Not selected');
  const generatedAt = loadRecommendationDate();

  const notice = location.state?.profileSubmitted ? (
    <StatusBanner
      type="success"
      title="Profile submitted"
      message={`Your profile for ${location.state.targetCareer || target} was saved and these recommendations were generated.${location.state.syncMessage || ''}`}
    />
  ) : null;

  const guestNotice = location.state?.quickProfileNotice && !user ? (
    <StatusBanner type="info" title="Guest results" message={location.state.quickProfileNotice} />
  ) : null;

  const guestLoginCta = !user && hasResult ? (
    <div className="guest-dashboard-cta">
      <p><Icon name="info" size={18} /> These results are stored in this browser only.</p>
      <Link to="/login" state={{ quickProfileNotice: 'Log in to save this profile and its recommendations.' }} className="btn btn-primary btn-small">
        Log in to save <Icon name="arrow-right" size={16} />
      </Link>
    </div>
  ) : null;

  if (!profile) {
    return (
      <div className="workspace-page dashboard-page">
        {notice}
        <EmptyDashboard user={user} />
      </div>
    );
  }

  const errorBanner = error && (
    <StatusBanner
      type={hasResult ? 'warning' : 'error'}
      title={hasResult ? 'Showing your saved results' : 'We could not load your recommendations'}
      message={`${error}${hasResult ? ' The results below are from your last successful update.' : ' Please try again in a moment.'}`}
    />
  );

  let content = null;
  if (!hasResult && loading) {
    content = (
      <div className="card dashboard-loading">
        <LoadingState label="Preparing your recommendations..." />
      </div>
    );
  } else if (!hasResult && !error) {
    content = (
      <div className="card dashboard-empty">
        <span className="empty-icon"><Icon name="sparkles" size={32} /></span>
        <h2>No recommendations yet</h2>
        <p className="lead">Create your first set of recommendations to open this section.</p>
        <button type="button" className="btn btn-primary" onClick={() => runRecommendations()} disabled={busy}>
          Generate my recommendations
        </button>
      </div>
    );
  } else if (hasResult && !section) {
    content = (
      <OverviewSection
        profile={profile}
        recommendation={recommendation}
        user={user}
        basePath={basePath}
        editPath={editPath}
        busy={busy}
        generatedAt={generatedAt}
        onRefresh={() => runRecommendations(true)}
      />
    );
  } else if (hasResult && section) {
    const sectionProps = { recommendation, profile, busy, generatedAt, onRefresh: () => runRecommendations(true) };
    const sections = {
      recommendations: <RecommendationsSection {...sectionProps} />,
      pathway: <PathwaySection {...sectionProps} />,
      'skill-gap': <SkillGapSection {...sectionProps} />,
      learning: <LearningSection {...sectionProps} />,
      training: <TrainingSection {...sectionProps} />,
    };
    content = (
      <>
        <Link to={basePath} className="db-back-link"><Icon name="arrow-right" size={15} /> Back to overview</Link>
        {sections[section] || sections.recommendations}
      </>
    );
  }

  return (
    <div className="workspace-page dashboard-page">
      {notice}
      {guestNotice}
      {errorBanner}
      {guestLoginCta}
      {content}
    </div>
  );
}
