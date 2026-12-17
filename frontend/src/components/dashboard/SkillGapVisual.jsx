import { motion, useReducedMotion } from 'motion/react';
import Icon from '../Icon';
import { asArray, asObject, coverageWidth, labelOf, textOr } from '../dashboard/dashboardUtils';

function groupByCategory(items) {
  return items.reduce((groups, item) => {
    const value = asObject(item);
    const label = labelOf(item);
    if (!label) return groups;
    const category = textOr(value.category, null);
    const key = category ? category.replace(/_/g, ' ') : 'General skills';
    groups[key] = groups[key] || [];
    groups[key].push(label);
    return groups;
  }, {});
}

export default function SkillGapVisual({ skillGap }) {
  const reduce = useReducedMotion();
  const matched = asArray(skillGap.matched_skills).filter((item) => labelOf(item));
  const missing = asArray(skillGap.missing_skills).filter((item) => labelOf(item));
  const total = matched.length + missing.length;
  const coverage = coverageWidth(skillGap.coverage);
  const missingGroups = Object.entries(groupByCategory(missing)).slice(0, 4);
  const matchedGroups = Object.entries(groupByCategory(matched)).slice(0, 4);
  const bars = [...matchedGroups.map(([name, items]) => ({ name, value: 100, tone: 'match', count: items.length })),
    ...missingGroups.map(([name, items]) => ({ name, value: Math.max(18, Math.round((matched.length / Math.max(total, 1)) * 100)), tone: 'gap', count: items.length }))].slice(0, 5);
  const radius = 54;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (coverage / 100) * circumference;

  return (
    <div className="skill-visual-grid">
      <div className="skill-radial-card">
        <div className="skill-radial">
          <svg viewBox="0 0 140 140" className="skill-radial-svg" aria-label={`Skill coverage ${Math.round(coverage)} percent`}>
            <circle cx="70" cy="70" r={radius} fill="none" stroke="#e6edf7" strokeWidth="12" />
            <motion.circle cx="70" cy="70" r={radius} fill="none" stroke="#2563eb" strokeWidth="12" strokeLinecap="round"
              strokeDasharray={circumference} initial={reduce ? false : { strokeDashoffset: circumference }}
              animate={{ strokeDashoffset: offset }} transition={{ duration: 0.9, ease: 'easeOut' }} transform="rotate(-90 70 70)" />
            <circle cx="70" cy="70" r="42" fill="#f8fbff" stroke="#dbeafe" />
          </svg>
          <div className="skill-radial-center">
            <strong>{Math.round(coverage)}%</strong>
            <span>Coverage</span>
          </div>
        </div>
        <div className="skill-radial-meta">
          <p className="db-eyebrow">Skill readiness</p>
          <h3>{matched.length} matched / {total || 0} required</h3>
          <p className="db-summary-copy">Based on your profile skills compared with the selected career requirements.</p>
          <div className="skill-radial-legend">
            <span><i className="dot dot-mid" /> Matched: {matched.length}</span>
            <span><i className="dot dot-gap" /> Missing: {missing.length}</span>
          </div>
        </div>
      </div>

      <div className="skill-bars-card">
        <div className="skill-bars-head">
          <p className="db-eyebrow">Category progress</p>
          <span className="db-empty-note">Matched categories are full; missing categories show focus areas.</span>
        </div>
        <div className="skill-bars">
          {bars.length ? bars.map((bar, index) => (
            <div className="skill-bar-row" key={`${bar.name}-${index}`}>
              <div className="skill-bar-label">
                <span>{bar.name}</span>
                <small>{bar.tone === 'match' ? 'Matched' : `${bar.count} to build`}</small>
              </div>
              <div className="skill-bar-track" aria-hidden="true">
                <motion.div className={`skill-bar-fill ${bar.tone === 'match' ? 'is-match' : 'is-gap'}`}
                  initial={reduce ? false : { width: 0 }} whileInView={{ width: `${bar.value}%` }} viewport={{ once: true }}
                  transition={{ duration: 0.7, delay: index * 0.06 }} />
              </div>
            </div>
          )) : <p className="db-empty-note">Skill categories will appear when recommendation data is available.</p>}
        </div>
        <div className="skill-bars-foot">
          <Icon name="info" size={15} />
          <span>Bars reflect real matched/missing skill groups from the recommendation.</span>
        </div>
      </div>
    </div>
  );
}
