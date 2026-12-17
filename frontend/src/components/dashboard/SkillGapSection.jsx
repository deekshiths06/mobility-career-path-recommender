import Icon from '../Icon';
import { motion, useReducedMotion } from 'motion/react';
import { asArray, asObject, coveragePercent, friendlyLabel, labelOf, textOr } from './dashboardUtils';
import {
  CoverageRing,
  EmptyNote,
  Pill,
  ProgressBar,
  SectionHeader,
  SkillChips,
} from './Shared';
import SkillGapVisual from './SkillGapVisual';

function groupByCategory(items) {
  return items.reduce((groups, item) => {
    const value = asObject(item);
    const label = labelOf(item);
    if (!label) return groups;
    const rawCategory = textOr(value.category, null);
    const category = rawCategory ? friendlyLabel(rawCategory) : 'General skills';
    groups[category] = groups[category] || [];
    groups[category].push(label);
    return groups;
  }, {});
}

export default function SkillGapSection({ recommendation }) {
  const reduce = useReducedMotion();
  const skillGap = asObject(recommendation.skill_gap);
  const learning = asObject(recommendation.learning);
  const matched = asArray(skillGap.matched_skills).filter((item) => labelOf(item));
  const missing = asArray(skillGap.missing_skills).filter((item) => labelOf(item));
  const matchedGroups = groupByCategory(matched);
  const missingGroups = groupByCategory(missing);
  const certificationAreas = asArray(learning.certifications)
    .map(asObject)
    .filter((item) => textOr(item.certification, null))
    .slice(0, 6);
  const reveal = reduce ? {} : { initial: { opacity: 0, y: 14 }, whileInView: { opacity: 1, y: 0 }, viewport: { once: true }, transition: { duration: 0.45 } };

  return (
    <div className="db-section" id="skill-gap">
      <SectionHeader
        icon="puzzle"
        eyebrow="Skill gap analysis"
        title="Skills for your target role"
        description="What your profile already covers and what to develop next."
      >
        <Pill tone="blue">{textOr(skillGap.career, 'Target career')}</Pill>
      </SectionHeader>

      <motion.section className="db-card db-coverage-card" {...reveal}>
        <div className="db-card-body">
          <SkillGapVisual skillGap={skillGap} />
        </div>
      </motion.section>

      <motion.section className="db-card db-coverage-card" {...reveal}>
        <div className="db-card-body db-coverage-hero">
          <CoverageRing value={skillGap.coverage} />
          <div className="db-coverage-copy">
            <p className="db-eyebrow">Skill coverage</p>
            <h2>{coveragePercent(skillGap.coverage)} of listed skills matched</h2>
            <p className="db-summary-copy">
              {matched.length} skill{matched.length === 1 ? '' : 's'} matched · {missing.length} skill{missing.length === 1 ? '' : 's'} to develop
            </p>
            <ProgressBar value={skillGap.coverage} label="Skill coverage" />
          </div>
        </div>
      </motion.section>

      <div className="db-section-grid db-section-grid-2">
        <section className="db-card">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="check" size={19} /></span>
              <div>
                <p className="db-eyebrow">Already covered</p>
                <h2>Your strengths</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body">
            {Object.keys(matchedGroups).length ? (
              Object.entries(matchedGroups).map(([category, items]) => (
                <div className="db-skill-group" key={category}>
                  <h3>{category}</h3>
                  <SkillChips items={items} tone="match" />
                </div>
              ))
            ) : <EmptyNote>Add your skills to see what already matches this career.</EmptyNote>}
          </div>
        </section>

        <section className="db-card">
          <header className="db-card-head">
            <div className="db-card-title">
              <span className="db-card-icon"><Icon name="target" size={19} /></span>
              <div>
                <p className="db-eyebrow">Develop next</p>
                <h2>Skills to focus on</h2>
              </div>
            </div>
          </header>
          <div className="db-card-body">
            {Object.keys(missingGroups).length ? (
              Object.entries(missingGroups).map(([category, items]) => (
                <div className="db-skill-group" key={category}>
                  <h3>{category}</h3>
                  <SkillChips items={items} tone="missing" />
                </div>
              ))
            ) : <EmptyNote>You already match every listed skill for this target.</EmptyNote>}
            {missing.length > 0 && (
              <p className="db-empty-note">
                <Icon name="arrow-right" size={14} /> See the learning page for courses that cover these skills.
              </p>
            )}
          </div>
        </section>
      </div>

      {certificationAreas.length > 0 && (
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
            <ul className="db-mini-list">
              {certificationAreas.map((item, index) => (
                <li key={`${item.certification}-${index}`}>
                  <strong>{textOr(item.certification)}</strong>
                  {asArray(item.related_skills).length > 0 && (
                    <span> · {asArray(item.related_skills).map(labelOf).filter(Boolean).slice(0, 4).join(', ')}</span>
                  )}
                </li>
              ))}
            </ul>
          </div>
        </section>
      )}
    </div>
  );
}
