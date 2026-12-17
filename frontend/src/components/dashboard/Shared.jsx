import { Link } from 'react-router-dom';
import { motion, useReducedMotion } from 'motion/react';
import Icon from '../Icon';
import { asArray, asObject, coverageWidth, hasText, labelOf, presentValue, safeUrl, textOr } from './dashboardUtils';

export function StatBox({ label, value }) {
  return (
    <div className="db-stat">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

export function Pill({ children, tone = 'neutral' }) {
  return <span className={`db-pill db-pill-${tone}`}>{children}</span>;
}

export function EmptyNote({ children }) {
  return <p className="db-empty-note">{children}</p>;
}

export function SectionHeader({ icon, eyebrow, title, description, children }) {
  return (
    <header className="db-section-head">
      <div className="db-section-head-main">
        <span className="db-section-icon"><Icon name={icon} size={23} /></span>
        <div>
          {eyebrow && <p className="db-eyebrow">{eyebrow}</p>}
          <h1>{title}</h1>
          {description && <p className="db-section-description">{description}</p>}
        </div>
      </div>
      {children && <div className="db-section-actions">{children}</div>}
    </header>
  );
}

export function DashboardCard({ id, icon, eyebrow, title, action, children, className = '' }) {
  return (
    <section className={`db-card ${className}`.trim()} id={id}>
      <header className="db-card-head">
        <div className="db-card-title">
          {icon && <span className="db-card-icon"><Icon name={icon} size={19} /></span>}
          <div>
            {eyebrow && <p className="db-eyebrow">{eyebrow}</p>}
            <h2>{title}</h2>
          </div>
        </div>
        {action && <div className="db-card-action">{action}</div>}
      </header>
      <div className="db-card-body">{children}</div>
    </section>
  );
}

export function DetailList({ items }) {
  const rows = (Array.isArray(items) ? items : []).filter((item) => item && item.label && presentValue(item.value));
  if (!rows.length) return null;
  return (
    <dl className="db-details">
      {rows.map((item, index) => (
        <div className="db-detail-row" key={`${item.label}-${index}`}>
          <dt>{item.label}</dt>
          <dd>{item.value}</dd>
        </div>
      ))}
    </dl>
  );
}

export function EvidenceDisclosure({ title = 'How was this calculated?', children }) {
  return (
    <details className="db-evidence">
      <summary><Icon name="database" size={17} /> {title}<Icon name="chevron-right" size={16} /></summary>
      <div className="db-evidence-body">{children}</div>
    </details>
  );
}

export function SkillChips({ items, tone = 'default' }) {
  const values = asArray(items)
    .map((item) => ({ value: asObject(item), label: labelOf(item) }))
    .filter(({ label }) => label);
  if (!values.length) return <EmptyNote>No skills to show in this group.</EmptyNote>;
  return (
    <ul className="db-chips">
      {values.map(({ value, label }, index) => {
        const detail = textOr(value.category, null);
        return (
          <li className={`db-chip db-chip-${tone}`} key={`${label}-${index}`}>
            <Icon name={tone === 'missing' ? 'alert' : 'check'} size={14} />
            <span>{label}</span>
            {detail && <small>{detail}</small>}
          </li>
        );
      })}
    </ul>
  );
}

export function CoverageRing({ value }) {
  return (
    <div
      className="db-coverage-ring"
      style={{ '--coverage': `${coverageWidth(value)}%` }}
      role="img"
      aria-label={`Skill coverage ${coverageWidth(value)} percent`}
    >
      <span>{Math.round(coverageWidth(value))}%</span>
    </div>
  );
}

export function ProgressBar({ value, label }) {
  const reduce = useReducedMotion();
  const width = coverageWidth(value);
  return (
    <div
      className="db-progress"
      role="progressbar"
      aria-label={label || 'Progress'}
      aria-valuenow={Math.round(width)}
      aria-valuemin={0}
      aria-valuemax={100}
    >
      {reduce ? <span style={{ width: `${width}%` }} /> : <motion.span initial={{ width: 0 }} whileInView={{ width: `${width}%` }} viewport={{ once: true }} transition={{ duration: 0.8, ease: 'easeOut' }} />}
    </div>
  );
}

export function ExternalLink({ href, children = 'Official course details' }) {
  const url = safeUrl(href);
  if (!url) return null;
  return <a href={url} target="_blank" rel="noreferrer">{children} <Icon name="arrow-right" size={13} /></a>;
}

export function MetricTile({ to, icon, label, value, detail, tone = 'blue' }) {
  const body = (
    <>
      <span className={`db-metric-icon db-metric-${tone}`}><Icon name={icon} size={19} /></span>
      <span className="db-metric-copy">
        <small>{label}</small>
        <strong>{value}</strong>
        {detail && <em>{detail}</em>}
      </span>
      <Icon name="chevron-right" size={16} />
    </>
  );
  const className = `db-metric db-metric-${tone}`;
  if (!to) return <div className={className}>{body}</div>;
  return <Link to={to} className={className}>{body}</Link>;
}

export function NoteList({ notes }) {
  const values = asArray(notes).filter(hasText);
  if (!values.length) return null;
  return (
    <ul className="db-note-list">
      {values.map((note, index) => <li key={`${note}-${index}`}>{note}</li>)}
    </ul>
  );
}
