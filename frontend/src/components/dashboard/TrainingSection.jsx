import Icon from '../Icon';
import { LEARNING_STATUSES } from '../../utils/constants';
import useLearningActivities from '../../hooks/useLearningActivities';
import {
  asArray,
  asObject,
  budgetPeriod,
  coursePrice,
  formatAmount,
  formatCost,
  hasText,
  reliableBudget,
  safeUrl,
  textOr,
} from './dashboardUtils';
import {
  DetailList,
  EmptyNote,
  Pill,
  ProgressBar,
  SectionHeader,
  StatBox,
} from './Shared';

function optionalRows(rows) {
  return rows.filter((row) => row.value);
}

function stableId(prefix, parts) {
  const slug = parts
    .filter(hasText)
    .join('|')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
  return `${prefix}:${slug || 'item'}`;
}

function activityFromCourse(course, targetCareer) {
  const item = asObject(course);
  const title = textOr(item.title, null);
  if (!title) return null;
  const skill = asArray(item.matched_missing_skills).find(hasText)
    || asArray(item.skills).find(hasText)
    || null;
  return {
    id: stableId('course', [item.id, title, item.provider]),
    title,
    provider: textOr(item.provider, null),
    skill,
    status: 'Not Started',
    type: 'Verified course',
    price: coursePrice(item),
    feeVerified: item.fee_verified === true,
    duration: item.duration_verified === true && hasText(item.duration) ? item.duration : null,
    durationVerified: item.duration_verified === true,
    sourceName: textOr(item.source_name, null),
    sourceUrl: safeUrl(item.source_url),
    lastVerified: textOr(item.last_verified, null),
    budgetFit: textOr(item.budget_fit, null),
    reason: textOr(item.reason, null),
    targetCareer,
  };
}

function activityFromTraining(item, targetCareer) {
  const trainingItem = asObject(item);
  const skill = textOr(trainingItem.skill, null);
  const title = textOr(trainingItem.training_focus, skill);
  if (!title) return null;
  const price = formatCost(trainingItem);
  return {
    id: stableId('training', [skill, title]),
    title,
    provider: null,
    skill,
    status: 'Not Started',
    type: 'Training focus',
    price: price === 'Price unavailable' ? null : price,
    feeVerified: false,
    duration: null,
    durationVerified: false,
    sourceName: textOr(trainingItem.source, null),
    sourceUrl: safeUrl(trainingItem.source_url),
    lastVerified: null,
    budgetFit: null,
    reason: textOr(trainingItem.reason, null),
    category: textOr(trainingItem.category, null),
    targetCareer,
  };
}

function ActivityStatusControl({ activity, onStatusChange }) {
  return (
    <select
      className="db-status-select"
      value={activity?.status || 'Not Started'}
      onChange={(event) => onStatusChange(activity.id, event.target.value)}
      aria-label={`Status for ${activity.title}`}
    >
      {LEARNING_STATUSES.map((status) => <option key={status} value={status}>{status}</option>)}
    </select>
  );
}

export default function TrainingSection({ profile, recommendation }) {
  const { activities, saveActivity, updateStatus } = useLearningActivities();
  const training = asObject(recommendation.training);
  const learning = asObject(recommendation.learning);
  const courses = asArray(learning.courses).map(asObject);
  const plan = asArray(training.plan).map(asObject);
  const budget = asObject(training.budget);
  const costed = asArray(budget.costed_skills).map(asObject);
  const unpriced = asArray(budget.unpriced_skills).filter(hasText);
  const complete = reliableBudget(budget);
  const total = formatAmount(budget.total_amount, budget.currency);
  const selectedBudget = asObject(profile.learning_budget);
  const selectedAmount = formatAmount(selectedBudget.amount, selectedBudget.currency);
  const learningBudget = asObject(learning.budget_summary);
  const learningTotal = formatAmount(learningBudget.total_amount, learningBudget.currency);
  const affordable = finite(learningBudget.affordable_count);
  const selected = finite(learningBudget.selected_count);
  const affordability = affordable !== null && selected !== null ? affordable / selected : null;
  const targetCareer = textOr(recommendation.target_career_requested || recommendation.career, null);
  const activityById = new Map(activities.map((activity) => [activity?.id, activity]));

  return (
    <div className="db-section" id="training">
      <SectionHeader
        icon="wallet"
        eyebrow="Training planner"
        title="Training planner"
        description="Plan what to learn next and keep track of your progress."
      >
        <Pill tone={complete ? 'success' : 'warning'}>{complete ? 'Budget ready' : 'Prices unavailable'}</Pill>
      </SectionHeader>

      <section className="db-card db-budget-card">
        <div className="db-card-body db-budget-hero">
          <div>
            <p className="db-eyebrow">Your selected budget</p>
            <h2>{textOr(selectedBudget.band, selectedAmount || 'Budget not set')}</h2>
            <p className="db-summary-copy">
              {selectedAmount ? `${selectedAmount} · ${budgetPeriod(selectedBudget.period)}` : textOr(budgetPeriod(selectedBudget.period), null)}
              {hasText(selectedBudget.mode) ? ` · ${selectedBudget.mode} learning` : ''}
            </p>
          </div>
          <div className="db-budget-divider" />
          <div>
            <p className="db-eyebrow">Training estimate</p>
            <strong className="db-budget-total">{complete ? total || 'Prices unavailable' : 'Prices unavailable'}</strong>
            <p className="db-summary-copy">
              {complete
                ? 'All listed training items have a price.'
                : 'Some prices are unavailable, so no total is shown.'}
            </p>
          </div>
          <div className="db-budget-stats">
            <StatBox label="Training items" value={String(plan.length)} />
            <StatBox label="Priced" value={String(costed.length)} />
            <StatBox label="Unpriced" value={String(unpriced.length)} />
          </div>
        </div>
      </section>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="check-circle" size={19} /></span>
            <div>
              <p className="db-eyebrow">Saved learning plan</p>
              <h2>Activities you are tracking</h2>
            </div>
          </div>
          <Pill tone={activities.length ? 'blue' : 'warning'}>{activities.length} saved</Pill>
        </header>
        <div className="db-card-body">
          {activities.length ? (
            <div className="db-activity-list">
              {activities.map((activity) => (
                <article className="db-activity-row" key={activity.id}>
                  <div>
                    <strong>{textOr(activity.title)}</strong>
                    <p className="db-summary-copy">
                      {[textOr(activity.provider, null), textOr(activity.skill, null), textOr(activity.targetCareer, null)]
                        .filter(Boolean)
                        .join(' · ')}
                    </p>
                  </div>
                  <ActivityStatusControl activity={activity} onStatusChange={updateStatus} />
                </article>
              ))}
            </div>
          ) : (
            <EmptyNote>No activities saved yet. Add a training focus or verified course below.</EmptyNote>
          )}
        </div>
      </section>

      <div className="db-section-grid db-section-grid-2">
        <section className="db-card">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="clipboard" size={19} /></span>
              <div>
                <p className="db-eyebrow">Training plan</p>
                <h2>What to focus on</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body">
            {plan.length ? (
              <div className="db-training-list">
                {plan.map((item, index) => {
                  const activity = activityFromTraining(item, targetCareer);
                  const saved = activity ? activityById.get(activity.id) : null;
                  return (
                    <article className="db-training-row" key={`${item.skill}-${index}`}>
                      <span className="db-training-index">{index + 1}</span>
                      <div>
                        <strong>{textOr(item.training_focus, textOr(item.skill))}</strong>
                        <DetailList items={optionalRows([
                          { label: 'Category', value: textOr(item.category, null) },
                          { label: 'Price', value: formatCost(item) === 'Price unavailable' ? null : formatCost(item) },
                        ])} />
                      </div>
                      {activity && (
                        saved
                          ? <ActivityStatusControl activity={saved} onStatusChange={updateStatus} />
                          : (
                            <button type="button" className="btn btn-secondary btn-small" onClick={() => saveActivity(activity)}>
                              Add to plan
                            </button>
                          )
                      )}
                    </article>
                  );
                })}
              </div>
            ) : <EmptyNote>No training items to plan yet.</EmptyNote>}
          </div>
        </section>

        <section className="db-card">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="wallet" size={19} /></span>
              <div>
                <p className="db-eyebrow">Learning budget</p>
                <h2>Affordability</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body">
            {affordability !== null && (
              <div className="db-affordability">
                <div className="db-affordability-head">
                  <strong>{Math.round(affordability * 100)}%</strong>
                  <span>{affordable} of {selected} selected courses fit the budget</span>
                </div>
                <ProgressBar value={affordability} label="Course affordability" />
              </div>
            )}
            <DetailList
              items={optionalRows([
                { label: 'Learning total', value: learningTotal },
                { label: 'Maximum considered', value: textOr(learningBudget.max_affordable_cost || learningBudget.max_cost, null) },
                { label: 'Free alternatives', value: textOr(learningBudget.free_alternative_count, null) },
                { label: 'Unaffordable items', value: textOr(learningBudget.unaffordable_count, null) },
              ])}
            />
            <p className="db-empty-note">{textOr(learningBudget.assumption, 'Fees are compared with the full programme fee shown on the official source.')}</p>
          </div>
        </section>
      </div>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="layers" size={19} /></span>
            <div>
              <p className="db-eyebrow">Catalog coverage</p>
              <h2>Price availability</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body db-price-columns">
          <div>
            <h3>Priced skills</h3>
            {costed.length ? (
              <ul className="db-mini-list">
                {costed.map((item, index) => (
                  <li key={`${item.skill}-${index}`}><strong>{textOr(item.skill)}</strong> · {formatAmount(item.amount, item.currency) || 'Price unavailable'}</li>
                ))}
              </ul>
            ) : <EmptyNote>Prices are not available for these skills yet.</EmptyNote>}
          </div>
          <div>
            <h3>Unpriced skills</h3>
            {unpriced.length ? (
              <ul className="db-chip-list db-chip-list-compact">
                {unpriced.map((skill, index) => <li className="db-chip db-chip-missing" key={`${skill}-${index}`}>{skill}</li>)}
              </ul>
            ) : <EmptyNote>{plan.length ? 'All training items have reported prices.' : 'No unpriced skills were reported.'}</EmptyNote>}
          </div>
        </div>
      </section>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="book-open" size={19} /></span>
            <div>
              <p className="db-eyebrow">Verified courses</p>
              <h2>Add a course to your plan</h2>
            </div>
          </div>
          <Pill tone="blue">{courses.length} available</Pill>
        </header>
        <div className="db-card-body">
          {courses.length ? (
            <div className="db-activity-list">
              {courses.map((course, index) => {
                const activity = activityFromCourse(course, targetCareer);
                const saved = activity ? activityById.get(activity.id) : null;
                return (
                  <article className="db-activity-row" key={`${course.id || course.title}-${index}`}>
                    <div>
                      <strong>{textOr(course.title, 'Verified course')}</strong>
                      <p className="db-summary-copy">
                        {[textOr(course.provider, null), activity?.price, textOr(activity?.skill, null)]
                          .filter(Boolean)
                          .join(' · ')}
                      </p>
                    </div>
                    {activity && (
                      saved
                        ? <ActivityStatusControl activity={saved} onStatusChange={updateStatus} />
                        : (
                          <button type="button" className="btn btn-secondary btn-small" onClick={() => saveActivity(activity)}>
                            Add to plan
                          </button>
                        )
                    )}
                  </article>
                );
              })}
            </div>
          ) : <EmptyNote>No verified courses matched your profile and budget.</EmptyNote>}
        </div>
      </section>
    </div>
  );
}

function finite(value) {
  const number = Number(value);
  return Number.isFinite(number) ? number : null;
}
