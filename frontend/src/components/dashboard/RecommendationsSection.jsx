import Icon from '../Icon';
import { asArray, asObject, coveragePercent, textOr } from './dashboardUtils';
import { EmptyNote, Pill, SectionHeader } from './Shared';

export default function RecommendationsSection({ recommendation, busy, onRefresh }) {
  const explanation = asObject(recommendation.explanation);
  const skillGap = asObject(recommendation.skill_gap);
  const eligObj = asObject(recommendation.eligibility);
  const eligibleRaw = recommendation.eligible ?? eligObj.eligible;
  const eligible = eligibleRaw === true;
  const guidanceMode = recommendation.guidance_mode || (recommendation.supported_by_dataset === false ? 'general_framework' : null);
  const matches = asArray(explanation.requirements_met).filter(Boolean).slice(0, 5);
  const checks = asArray(explanation.requirements_to_check).filter(Boolean).slice(0, 5);
  const skills = asArray(explanation.skills_to_improve).filter(Boolean).slice(0, 8);
  const courses = asArray(explanation.courses_for_those_skills).map(asObject).slice(0, 4);
  const coverage = skillGap.coverage === undefined || skillGap.coverage === null ? null : coveragePercent(skillGap.coverage);

  return (
    <div className="db-section" id="recommendations">
      <SectionHeader
        icon="sparkles"
        eyebrow="Career recommendations"
        title={textOr(recommendation.career, 'Your recommendation')}
        description="How well your profile fits this career and what to focus on next."
      >
        <button type="button" className="btn btn-secondary" onClick={onRefresh} disabled={busy}>
          <Icon name="refresh" size={16} /> Generate new recommendation
        </button>
      </SectionHeader>

      <div className="db-section-grid db-section-grid-2">
        <section className="db-card db-card-feature">
          <div className="db-card-body db-feature-body">
            <Pill tone={eligibleRaw === null ? 'blue' : (eligible ? 'success' : 'warning')}>{eligibleRaw === null ? 'Estimated guidance' : (eligible ? 'Meets core checks' : 'Needs review')}</Pill>
            {guidanceMode && <Pill tone="warning">General preparation plan</Pill>}
            <h2>{textOr(recommendation.career, 'Target career')}</h2>
            <p className="db-feature-copy">
              {textOr(
                explanation.why_this_career,
                'Your recommendation summary will appear here once it is ready.',
              )}
            </p>
            {coverage && (
              <p className="db-feature-note">
                Your current skill coverage for this career is {coverage}.
              </p>
            )}
          </div>
        </section>

        <section className="db-card">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="shield-check" size={19} /></span>
              <div>
                <p className="db-eyebrow">Fit checks</p>
                <h2>{guidanceMode ? 'Requirements to verify' : 'Requirements overview'}</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body db-fit-columns">
            <div>
              <h3><Icon name="check" size={16} /> What matches</h3>
              {matches.length ? (
                <ul className="db-mini-list">{matches.map((item, index) => <li key={`${item}-${index}`}>{textOr(item)}</li>)}</ul>
              ) : <EmptyNote>Add more profile details to see your matches.</EmptyNote>}
            </div>
            <div>
              <h3><Icon name="alert" size={16} /> Check before applying</h3>
              {checks.length ? (
                <ul className="db-mini-list">{checks.map((item, index) => <li key={`${item}-${index}`}>{textOr(item)}</li>)}</ul>
              ) : <EmptyNote>No other checks to review right now.</EmptyNote>}
            </div>
          </div>
        </section>
      </div>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="lightbulb" size={19} /></span>
            <div>
              <p className="db-eyebrow">Skill priorities</p>
              <h2>Build these next</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body">
          {skills.length ? (
            <ul className="db-chip-list">
              {skills.map((skill, index) => (
                <li className="db-chip" key={`${skill}-${index}`}>
                  <Icon name="target" size={14} /> <span>{textOr(skill)}</span>
                </li>
              ))}
            </ul>
          ) : <EmptyNote>You already match the listed skills for this career.</EmptyNote>}

          {courses.length > 0 && (
            <div className="db-course-list">
              <h3>Courses that can help</h3>
              {courses.map((course, index) => (
                <article className="db-course-row" key={`${course.title}-${index}`}>
                  <div>
                    <strong>{textOr(course.title)}</strong>
                    {textOr(course.provider, null) && <span>{course.provider}</span>}
                  </div>
                  {textOr(course.reason, null) && <p>{course.reason}</p>}
                  {textOr(course.helps_with, null) && <small>Builds: {course.helps_with}</small>}
                </article>
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  );
}
