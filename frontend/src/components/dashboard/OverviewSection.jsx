import { Link } from 'react-router-dom';
import { motion, useReducedMotion } from 'motion/react';
import Icon from '../Icon';
import LoadingState from '../LoadingState';
import {
  asArray,
  asObject,
  budgetPeriod,
  coveragePercent,
  displayList,
  firstName,
  formatAmount,
  reliableBudget,
  textOr,
} from './dashboardUtils';
import { DetailList, MetricTile, Pill, ProgressBar } from './Shared';

function profileRows(profile, userType) {
  const rows = userType === 'Employee'
    ? [
        { label: 'Current role', value: textOr(profile.job_title || profile.job_role, null) },
        { label: 'Industry', value: textOr(profile.current_industry, null) },
        { label: 'Experience', value: textOr(profile.years_experience, null) },
        { label: 'Expertise', value: displayList(profile.areas_of_expertise) },
        { label: 'Goal', value: textOr(profile.mobility_goal || profile.target_career, null) },
      ]
    : [
        { label: 'Education', value: textOr(profile.education_level || profile.highest_qualification, null) },
        { label: 'Stream', value: textOr(profile.stream || profile.academic_stream, null) },
        { label: 'Interests', value: displayList(profile.fields_of_interest) || textOr(profile.field_of_interest, null) },
        { label: 'Skills', value: displayList(profile.technical_skills) },
        { label: 'Goal', value: textOr(profile.target_career, null) },
      ];
  return rows.filter((row) => row.value);
}

function budgetLine(profile) {
  const budget = asObject(profile.learning_budget);
  const amount = formatAmount(budget.amount, budget.currency);
  const band = textOr(budget.band, null);
  if (amount && band) return `${band} (${amount}, ${budgetPeriod(budget.period)})`;
  return amount || band || null;
}

function formatGeneratedDate(value) {
  if (!value) return null;
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return null;
  return `Updated ${date.toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' })}`;
}

export default function OverviewSection({ profile, recommendation, user, basePath, busy, generatedAt, onRefresh, editPath }) {
  const reduce = useReducedMotion();
  const userType = user?.user_type || profile.user_type || 'Student';
  const explanation = asObject(recommendation.explanation);
  const skillGap = asObject(recommendation.skill_gap);
  const pathway = asObject(recommendation.pathway);
  const training = asObject(recommendation.training);
  const learning = asObject(recommendation.learning);
  const eligible = recommendation.eligible === true || asObject(recommendation.eligibility).eligible === true;
  const target = textOr(profile.custom_target_career || profile.target_career || recommendation.career, 'Not selected');
  const courses = asArray(learning.courses).map(asObject);
  const credentials = asArray(learning.credentials).map(asObject);
  const improvements = asArray(explanation.skills_to_improve).filter(Boolean).slice(0, 5);
  const budgetComplete = reliableBudget(training.budget);
  const trainingTotal = formatAmount(training.budget?.total_amount, training.budget?.currency);
  const learningBudget = asObject(learning.budget_summary);
  const learningTotal = formatAmount(learningBudget.total_amount, learningBudget.currency) || 'Budget not set';
  const steps = Math.max(0, asArray(pathway.path).length - 2);
  const startingPoint = textOr(asObject(pathway.starting_position).label, textOr(pathway.start_career, null));
  const generatedLabel = formatGeneratedDate(generatedAt);
  const budgetLabel = budgetLine(profile);
  const rows = profileRows(profile, userType);
  const cardMotion = reduce ? {} : { initial: { opacity: 0, y: 16 }, animate: { opacity: 1, y: 0 }, transition: { duration: 0.45 } };

  return (
    <div className="db-overview">
      <motion.section className="db-hero" {...cardMotion}>
        <div className="db-hero-main">
          <div className="db-hero-kicker">
            <span className="db-hero-mark"><Icon name="sparkles" size={23} /></span>
            <span>{userType} workspace</span>
            <Pill tone={eligible ? 'success' : 'warning'}>{eligible ? 'Eligible' : 'Check fit'}</Pill>
          </div>
          <h1>Welcome back, {firstName(user?.full_name)}</h1>
          <p className="db-hero-lead">
            {textOr(
              explanation.why_this_career,
              `Your ${target} recommendation is ready with a learning route and skills to focus on.`,
            )}
          </p>
          <div className="db-hero-tags">
            <span><Icon name="target" size={15} /> {target}</span>
            {budgetLabel && <span><Icon name="wallet" size={15} /> {budgetLabel}</span>}
            {generatedLabel && <span><Icon name="clock" size={15} /> {generatedLabel}</span>}
          </div>
        </div>
        <div className="db-hero-actions">
          {busy && <LoadingState label="Updating..." />}
          <button type="button" className="btn btn-secondary" onClick={onRefresh} disabled={busy}>
            <Icon name="refresh" size={16} /> Generate new recommendation
          </button>
          <Link to={editPath} className="btn btn-primary"><Icon name="user" size={16} /> Edit profile</Link>
        </div>
      </motion.section>

      <motion.section className="db-metrics" aria-label="Recommendation summary" initial={reduce ? false : 'hidden'} animate={reduce ? undefined : 'show'} variants={reduce ? undefined : { hidden: {}, show: { transition: { staggerChildren: 0.06, delayChildren: 0.08 } } }}>
        {[
          { to: `${basePath}#recommendations`, icon: 'sparkles', label: 'Recommendation', value: target, detail: eligible ? 'Eligible for this target' : 'Review fit details', tone: 'blue' },
          { to: `${basePath}#skill-gap`, icon: 'puzzle', label: 'Skill coverage', value: coveragePercent(skillGap.coverage), detail: `${asArray(skillGap.missing_skills).length} skills to develop`, tone: 'teal' },
          { to: `${basePath}#pathway`, icon: 'route', label: 'Pathway', value: `${steps} step${steps === 1 ? '' : 's'}`, detail: textOr(pathway.target_career, target), tone: 'indigo' },
          { to: `${basePath}#learning`, icon: 'book-open', label: 'Learning', value: `${courses.length} course${courses.length === 1 ? '' : 's'}`, detail: `${credentials.length} credential${credentials.length === 1 ? '' : 's'} · ${asArray(learning.certifications).length} focus area${asArray(learning.certifications).length === 1 ? '' : 's'}`, tone: 'violet' },
          { to: `${basePath}#training`, icon: 'wallet', label: 'Training budget', value: budgetComplete ? trainingTotal || 'Prices unavailable' : 'Prices unavailable', detail: `${asArray(training.plan).length} training item${asArray(training.plan).length === 1 ? '' : 's'}`, tone: 'amber' },
          { icon: 'wallet', label: 'Learning budget', value: learningTotal, detail: `${asArray(learningBudget.unaffordable_items).length} unaffordable item${asArray(learningBudget.unaffordable_items).length === 1 ? '' : 's'}`, tone: 'teal' },
        ].map((item) => (
          <motion.div key={item.label} variants={reduce ? undefined : { hidden: { opacity: 0, y: 14 }, show: { opacity: 1, y: 0, transition: { duration: 0.38 } } }}>
            <MetricTile {...item} />
          </motion.div>
        ))}
      </motion.section>

      <div className="db-overview-grid">
        <section className="db-card db-profile-panel">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name={userType === 'Employee' ? 'briefcase' : 'graduation-cap'} size={19} /></span>
              <div>
                <p className="db-eyebrow">Your profile</p>
                <h2>{userType} snapshot</h2>
              </div>
            </div>
            <Link to={editPath} className="db-text-link">Edit <Icon name="arrow-right" size={14} /></Link>
          </header>
          <div className="db-card-body">
            {rows.length ? <DetailList items={rows} /> : <p className="db-empty-note">Your profile has no saved details yet.</p>}
            <Link to={user ? '/select-user' : '/register'} className="db-text-link">
              {user ? 'Review profile type' : 'Create an account'} <Icon name="arrow-right" size={14} />
            </Link>
          </div>
        </section>

        <section className="db-card db-fit-panel">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="info" size={19} /></span>
              <div>
                <p className="db-eyebrow">Why this career</p>
                <h2>Fit summary</h2>
              </div>
            </div>
            <Pill tone={eligible ? 'success' : 'warning'}>{eligible ? 'Meets core checks' : 'Needs review'}</Pill>
          </header>
          <div className="db-card-body">
            <p className="db-summary-copy">{textOr(explanation.why_this_career, 'Your recommendation summary will appear here once it is ready.')}</p>
            <div className="db-fit-columns">
              {asArray(explanation.requirements_met).length > 0 && (
                <div>
                  <h3><Icon name="check" size={16} /> What matches</h3>
                  <ul className="db-mini-list">{asArray(explanation.requirements_met).map((item, index) => <li key={`${item}-${index}`}>{textOr(item)}</li>)}</ul>
                </div>
              )}
              {asArray(explanation.requirements_to_check).length > 0 && (
                <div>
                  <h3><Icon name="alert" size={16} /> Check next</h3>
                  <ul className="db-mini-list">{asArray(explanation.requirements_to_check).map((item, index) => <li key={`${item}-${index}`}>{textOr(item)}</li>)}</ul>
                </div>
              )}
            </div>
          </div>
        </section>

        <section className="db-card db-actions-panel">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="lightbulb" size={19} /></span>
              <div>
                <p className="db-eyebrow">Next best actions</p>
                <h2>Start here</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body db-action-list">
            <div className="db-action-item">
              <span className="db-action-index">1</span>
              <div>
                <strong>Develop priority skills</strong>
                <p>{improvements.length ? improvements.join(', ') : 'See the skills to focus on for this target.'}</p>
              </div>
              <Link to={`${basePath}#skill-gap`} className="db-text-link">View gaps <Icon name="arrow-right" size={14} /></Link>
            </div>
            <div className="db-action-item">
              <span className="db-action-index">2</span>
              <div>
                <strong>Review verified courses</strong>
                <p>{courses.length ? courses.slice(0, 2).map((course) => textOr(course.title)).join(' · ') : 'No verified courses matched your profile and budget.'}</p>
              </div>
              <Link to={`${basePath}#learning`} className="db-text-link">Explore <Icon name="arrow-right" size={14} /></Link>
            </div>
            <div className="db-action-item">
              <span className="db-action-index">3</span>
              <div>
                <strong>Follow the pathway</strong>
                <p>{startingPoint || 'Your current stage'} → {textOr(pathway.target_career, target)}</p>
              </div>
              <Link to={`${basePath}#pathway`} className="db-text-link">Open <Icon name="arrow-right" size={14} /></Link>
            </div>
          </div>
        </section>

        <section className="db-card db-coverage-panel">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="target" size={19} /></span>
              <div>
                <p className="db-eyebrow">Readiness</p>
                <h2>Skill coverage</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body">
            <div className="db-readiness-head">
              <strong>{coveragePercent(skillGap.coverage)}</strong>
              <span>{asArray(skillGap.matched_skills).length} of {asArray(skillGap.requirements).length} skills matched</span>
            </div>
            <ProgressBar value={skillGap.coverage} label="Skill coverage" />
            <p className="db-empty-note">
              {asArray(skillGap.missing_skills).length
                ? `${asArray(skillGap.missing_skills).length} skills to focus on for this target.`
                : 'You already match every listed skill for this target.'}
            </p>
          </div>
        </section>
      </div>
    </div>
  );
}
