import Icon from '../Icon';
import { asArray, asObject, courseDuration, coursePrice, labelOf, listText, textOr } from './dashboardUtils';
import { DetailList, EmptyNote, ExternalLink, Pill, SectionHeader, SkillChips } from './Shared';

function optionalRows(rows) {
  return rows.filter((row) => row.value);
}

export default function LearningSection({ recommendation }) {
  const learning = asObject(recommendation.learning);
  const courses = asArray(learning.courses).map(asObject);
  const certifications = asArray(learning.certifications).map(asObject);

  return (
    <div className="db-section" id="learning">
      <SectionHeader
        icon="book-open"
        eyebrow="Learning resources"
        title="Learn what this role needs"
        description="Courses and certification areas that can help you prepare for your target."
      >
        <Pill tone="blue">{courses.length} course{courses.length === 1 ? '' : 's'}</Pill>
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
                <article className="db-course-card" key={`${course.id || course.title}-${index}`}>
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
                </article>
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
                  <article className="db-cert-card" key={`${certification.certification}-${index}`}>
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
                  </article>
                );
              })}
            </div>
          ) : <EmptyNote>No certification areas matched this target.</EmptyNote>}
        </div>
      </section>
    </div>
  );
}
