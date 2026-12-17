import { motion, useReducedMotion } from 'motion/react';
import Icon from '../Icon';
import {
  asArray,
  asObject,
  courseDuration,
  coursePrice,
  credentialDuration,
  credentialPrice,
  credentialTypeLabel,
  examRequiredText,
  labelOf,
  listText,
  textOr,
} from './dashboardUtils';
import { DetailList, EmptyNote, ExternalLink, Pill, SectionHeader, SkillChips } from './Shared';
import { CourseVisual } from './DashboardVisualBits';

function optionalRows(rows) {
  return rows.filter((row) => row.value);
}

function trackText(tracks) {
  const values = asArray(tracks).map((track) => {
    if (track === 'student') return 'Students';
    if (track === 'employee') return 'Employees';
    return textOr(track, null);
  }).filter(Boolean);
  return values.length ? values.join(', ') : null;
}

export default function LearningSection({ recommendation }) {
  const reduce = useReducedMotion();
  const learning = asObject(recommendation.learning);
  const courses = asArray(learning.courses).map(asObject);
  const credentials = asArray(learning.credentials).map(asObject);
  const certifications = asArray(learning.certifications).map(asObject);
  const reveal = (delay = 0) => reduce ? {} : { initial: { opacity: 0, y: 16 }, whileInView: { opacity: 1, y: 0 }, viewport: { once: true, amount: 0.15 }, transition: { duration: 0.45, delay } };

  return (
    <div className="db-section" id="learning">
      <SectionHeader
        icon="book-open"
        eyebrow="Learning resources"
        title="Learn what this role needs"
        description="Courses, official certifications, and certification areas that can help you prepare for your target."
      >
        <Pill tone="blue">{courses.length} course{courses.length === 1 ? '' : 's'}</Pill>
        <Pill tone="success">{credentials.length} credential{credentials.length === 1 ? '' : 's'}</Pill>
      </SectionHeader>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="book-open" size={19} /></span>
            <div>
              <p className="db-eyebrow">Courses</p>
              <h2>Courses to consider</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body">
          {courses.length ? (
            <div className="db-course-grid">
              {courses.map((course, index) => (
                <motion.article className="db-course-card" key={`${course.id || course.title}-${index}`} {...reveal(index * 0.04)} whileHover={reduce ? undefined : { y: -4, transition: { duration: 0.2 } }}>
                  <CourseVisual title={textOr(course.title, 'Course')} />
                  <header>
                    <div>
                      {textOr(course.provider, null) && <p className="db-eyebrow">{course.provider}</p>}
                      <h3>{textOr(course.title, 'Course')}</h3>
                    </div>
                    <Pill tone={course.is_free === true || course.fee_amount === 0 ? 'success' : 'blue'}>{coursePrice(course)}</Pill>
                  </header>
                  {textOr(course.reason, null) && <p className="db-course-reason">{course.reason}</p>}
                  <DetailList
                    items={optionalRows([
                      { label: 'Duration', value: courseDuration(course) === 'Not verified' ? null : courseDuration(course) },
                      { label: 'Modes', value: listText(asArray(course.modes)) },
                      { label: 'Checked on', value: textOr(course.last_verified, null) },
                    ])}
                  />
                  {asArray(course.matched_missing_skills).length > 0 && (
                    <div className="db-course-skills">
                      <small>Covers these focus skills</small>
                      <SkillChips items={asArray(course.matched_missing_skills)} tone="missing" />
                    </div>
                  )}
                  {asArray(course.skills).length > 0 && (
                    <SkillChips items={asArray(course.skills)} tone="default" />
                  )}
                  <footer className="db-course-footer">
                    <ExternalLink href={course.source_url} />
                  </footer>
                </motion.article>
              ))}
            </div>
          ) : <EmptyNote>No verified courses matched your profile and budget. Try updating your skills or budget.</EmptyNote>}
        </div>
      </section>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="award" size={19} /></span>
            <div>
              <p className="db-eyebrow">Credentials and certifications</p>
              <h2>Official certifications to consider</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body">
          {credentials.length ? (
            <div className="db-course-grid">
              {credentials.map((credential, index) => {
                const priceTone = credential.budget_fit === 'free'
                  ? 'success'
                  : credential.budget_fit === 'price_unverified' ? 'warning' : 'blue';
                return (
                  <motion.article className="db-course-card" key={`${credential.id || credential.title}-${index}`} {...reveal(index * 0.04)} whileHover={reduce ? undefined : { y: -4, transition: { duration: 0.2 } }}>
                    <div className="credential-visual" aria-hidden="true"><Icon name="award" size={26} /></div>
                    <header>
                      <div>
                        {textOr(credential.provider, null) && <p className="db-eyebrow">{credential.provider}</p>}
                        <h3>{textOr(credential.title, 'Credential')}</h3>
                      </div>
                      <Pill tone={priceTone}>{credentialPrice(credential)}</Pill>
                    </header>
                    {textOr(credential.reason, null) && <p className="db-course-reason">{credential.reason}</p>}
                    <DetailList
                      items={optionalRows([
                        { label: 'Type', value: credentialTypeLabel(credential.credential_type) },
                        { label: 'Level', value: textOr(credential.level, null) },
                        { label: 'For', value: trackText(credential.tracks) },
                        { label: 'Exam required', value: examRequiredText(credential.exam_required) },
                        { label: 'Prerequisites', value: textOr(credential.prerequisites, null) },
                        { label: 'Fee note', value: textOr(credential.official_fee_note, null) },
                        { label: 'Duration', value: credentialDuration(credential) },
                        { label: 'Modes', value: listText(asArray(credential.modes)) },
                        { label: 'Checked on', value: textOr(credential.last_verified, null) },
                      ])}
                    />
                    {asArray(credential.matched_missing_skills).length > 0 && (
                      <div className="db-course-skills">
                        <small>Covers these focus skills</small>
                        <SkillChips items={asArray(credential.matched_missing_skills)} tone="missing" />
                      </div>
                    )}
                    {asArray(credential.skills).length > 0 && (
                      <SkillChips items={asArray(credential.skills)} tone="default" />
                    )}
                    <footer className="db-course-footer">
                      <ExternalLink href={credential.source_url}>Official certification details</ExternalLink>
                    </footer>
                  </motion.article>
                );
              })}
            </div>
          ) : <EmptyNote>No official credential matched your profile, learner type, and budget. Try updating your budget or interests.</EmptyNote>}
        </div>
      </section>

      <section className="db-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="award" size={19} /></span>
            <div>
              <p className="db-eyebrow">Certification areas</p>
              <h2>Useful next steps</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body">
          {certifications.length ? (
            <div className="db-cert-grid">
              {certifications.map((certification, index) => {
                const related = asArray(certification.related_skills).map(asObject);
                return (
                  <motion.article className="db-cert-card" key={`${certification.certification}-${index}`} {...reveal(index * 0.04)} whileHover={reduce ? undefined : { y: -3, transition: { duration: 0.2 } }}>
                    <header>
                      <span className="db-cert-icon"><Icon name="award" size={18} /></span>
                      <div>
                        <h3>{textOr(labelOf(certification), 'Certification area')}</h3>
                      </div>
                    </header>
                    {textOr(certification.reason, null) && <p className="db-course-reason">{certification.reason}</p>}
                    {related.length > 0 && (
                      <SkillChips items={related} tone="missing" />
                    )}
                    <DetailList
                      items={optionalRows([
                        { label: 'Provider', value: textOr(certification.provider, null) },
                        { label: 'Price', value: textOr(certification.price, null) },
                        { label: 'Duration', value: textOr(certification.duration, null) },
                      ])}
                    />
                    <ExternalLink href={certification.source_url} />
                  </motion.article>
                );
              })}
            </div>
          ) : <EmptyNote>No certification areas matched this target.</EmptyNote>}
        </div>
      </section>
    </div>
  );
}
