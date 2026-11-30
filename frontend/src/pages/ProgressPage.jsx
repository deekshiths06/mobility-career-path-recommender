import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import useLearningActivities from '../hooks/useLearningActivities';
import { LEARNING_STATUSES } from '../utils/constants';
import { loadProfile, loadRecommendation } from '../utils/storage';
import {
  asArray,
  asObject,
  budgetPeriod,
  formatAmount,
  hasText,
  textOr,
} from '../components/dashboard/dashboardUtils';
import {
  DetailList,
  ExternalLink,
  Pill,
  ProgressBar,
  StatBox,
} from '../components/dashboard/Shared';

const STATUS_TONES = {
  'Not Started': 'neutral',
  'In Progress': 'blue',
  Completed: 'success',
};

function gapSkills(recommendation) {
  const gap = asObject(asObject(recommendation).skill_gap);
  return asArray(gap.missing_skills)
    .map((item) => {
      if (hasText(item)) return item;
      return textOr(asObject(item).skill, null);
    })
    .filter(Boolean)
    .slice(0, 6);
}

function StatusSelect({ activity, onChange }) {
  return (
    <select
      className="db-status-select"
      value={activity.status || 'Not Started'}
      onChange={(event) => onChange(activity.id, event.target.value)}
      aria-label={`Status for ${activity.title}`}
    >
      {LEARNING_STATUSES.map((status) => <option key={status} value={status}>{status}</option>)}
    </select>
  );
}

export default function ProgressPage() {
  const { activities, updateStatus } = useLearningActivities();
  const profile = asObject(loadProfile());
  const saved = asObject(loadRecommendation());
  const targetCareer = textOr(saved.target_career_requested || saved.career, null);
  const currentRole = textOr(
    profile.job_title
      || profile.job_role
      || profile.current_academic_level
      || profile.highest_qualification,
    null,
  );
  const gaps = gapSkills(saved);
  const budget = asObject(profile.learning_budget);
  const budgetAmount = formatAmount(budget.amount, budget.currency);
  const budgetText = [textOr(budget.band, null), budgetAmount].filter(Boolean).join(' · ') || null;
  const counts = LEARNING_STATUSES.reduce((result, status) => ({
    ...result,
    [status]: activities.filter((activity) => activity?.status === status).length,
  }), {});
  const completedRatio = activities.length ? counts.Completed / activities.length : 0;

  return (
    <div className="workspace-page progress-page">
      <header className="db-section-head progress-head">
        <div className="db-section-head-main">
          <span className="db-section-icon"><Icon name="trending-up" size={23} /></span>
          <div>
            <p className="db-eyebrow">Workspace</p>
            <h1>My Progress</h1>
            <p className="db-section-description">Your saved learning activities and their real status.</p>
          </div>
        </div>
        <Pill tone={activities.length ? 'blue' : 'neutral'}>
          {activities.length} saved {activities.length === 1 ? 'activity' : 'activities'}
        </Pill>
      </header>

      <section className="progress-summary" aria-label="Learning activity summary">
        <StatBox label="Total activities" value={String(activities.length)} />
        <StatBox label="Not started" value={String(counts['Not Started'])} />
        <StatBox label="In progress" value={String(counts['In Progress'])} />
        <StatBox label="Completed" value={String(counts.Completed)} />
      </section>

      <section className="db-card progress-focus">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="target" size={19} /></span>
            <div>
              <p className="db-eyebrow">Current focus</p>
              <h2>What you are working toward</h2>
            </div>
          </div>
          {saved && <Pill tone="success">Recommendation saved</Pill>}
        </header>
        <div className="db-card-body progress-focus-grid">
          <div className="progress-focus-item">
            <small>Target career</small>
            <strong>{targetCareer || 'Not selected yet'}</strong>
            {!targetCareer && (
              <Link to="/dashboard" className="progress-inline-link">Open recommendation <Icon name="arrow-right" size={13} /></Link>
            )}
          </div>
          <div className="progress-focus-item">
            <small>Current position</small>
            <strong>{currentRole || 'Not provided'}</strong>
          </div>
          <div className="progress-focus-item">
            <small>Skill gaps</small>
            {gaps.length ? (
              <ul className="db-chip-list db-chip-list-compact">
                {gaps.map((skill, index) => <li className="db-chip db-chip-missing" key={`${skill}-${index}`}>{skill}</li>)}
              </ul>
            ) : <strong>None reported</strong>}
          </div>
          <div className="progress-focus-item">
            <small>Learning budget</small>
            <strong>{budgetText || 'Not provided'}</strong>
            <span>{budgetText ? budgetPeriod(budget.period) : 'Add a budget in your profile'}</span>
          </div>
        </div>
      </section>

      <section className="progress-activities">
        <header className="progress-activities-head">
          <div>
            <p className="db-eyebrow">Learning activities</p>
            <h2>Activities from your training planner</h2>
            <p className="db-summary-copy">
              {activities.length
                ? `${counts.Completed} of ${activities.length} activities completed`
                : 'No activities have been saved yet.'}
            </p>
          </div>
          <Link to="/dashboard#training" className="btn btn-secondary btn-small">
            Open Training Planner <Icon name="arrow-right" size={15} />
          </Link>
        </header>

        {activities.length > 0 && (
          <div className="progress-completed">
            <div className="db-affordability-head">
              <strong>{counts.Completed} / {activities.length}</strong>
              <span>Completed from actual activity statuses</span>
            </div>
            <ProgressBar value={completedRatio} label="Completed learning activities" />
          </div>
        )}

        {activities.length ? (
          <div className="progress-activity-list">
            {activities.map((activity) => (
              <article className="progress-activity" key={activity.id}>
                <header className="progress-activity-head">
                  <div>
                    <p className="db-eyebrow">{textOr(activity.type, 'Learning activity')}</p>
                    <h3>{textOr(activity.title)}</h3>
                  </div>
                  <Pill tone={STATUS_TONES[activity.status] || 'neutral'}>{activity.status || 'Not Started'}</Pill>
                </header>
                <DetailList
                  items={[
                    { label: 'Provider', value: textOr(activity.provider, null) },
                    { label: 'Related skill', value: textOr(activity.skill, null) },
                    { label: 'Price', value: activity.price ? `${activity.price}${activity.feeVerified ? ' · verified' : ''}` : null },
                    { label: 'Duration', value: activity.duration ? `${activity.duration}${activity.durationVerified ? ' · verified' : ''}` : null },
                    { label: 'Source', value: activity.sourceName },
                    { label: 'Verified on', value: activity.lastVerified },
                    { label: 'Budget fit', value: activity.budgetFit },
                  ].filter((row) => row.value)}
                />
                {activity.reason && <p className="db-summary-copy">{activity.reason}</p>}
                <footer className="progress-activity-foot">
                  <StatusSelect activity={activity} onChange={updateStatus} />
                  {activity.sourceUrl && <ExternalLink href={activity.sourceUrl} />}
                </footer>
              </article>
            ))}
          </div>
        ) : (
          <div className="card progress-empty">
            <span className="auth-badge"><Icon name="trending-up" size={22} /></span>
            <h3>No saved activities yet</h3>
            <p className="muted">
              Save a training focus or verified course in the Training Planner, then set its status to
              In Progress or Completed. Nothing is marked complete automatically.
            </p>
            <Link to="/dashboard#training" className="btn btn-primary btn-small">
              Open Training Planner <Icon name="arrow-right" size={16} />
            </Link>
          </div>
        )}
      </section>

      {activities.length > 0 && (
        <p className="progress-note">
          <Icon name="shield-check" size={15} /> Activities are stored for this account in this browser.
        </p>
      )}
    </div>
  );
}
