import { useMemo, useState } from 'react';
import { motion, useReducedMotion } from 'motion/react';

const STAGES = [
  { key: 'education', label: 'Education', detail: 'Your academic foundation', icon: 'M12 3 2 8l10 5 8-4v5l2 1V8L12 3Zm-5 9.2V15c0 1.7 2.2 3 5 3s5-1.3 5-3v-2.8l-5 2.5-5-2.5Z' },
  { key: 'skills', label: 'Skills', detail: 'Strengths you bring', icon: 'M9 5h6M9 9h6M9 13h3M5 3h14a2 2 0 0 1 2 2v14l-4-3H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z' },
  { key: 'experience', label: 'Experience', detail: 'Work and projects', icon: 'M9 7V6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v1M3 10h18M5 7h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Z' },
  { key: 'learning', label: 'Learning', detail: 'Courses that close gaps', icon: 'M6 4h9a2 2 0 0 1 2 2v13l-3-2-3 2-3-2-3 2V6a2 2 0 0 1 1-2Zm3 4h6M9 11h4' },
  { key: 'target', label: 'Target Career', detail: 'The role you aim for', icon: 'M12 21s7-4.4 7-10a7 7 0 1 0-14 0c0 5.6 7 10 7 10Zm0-7.2a2.8 2.8 0 1 0 0-5.6 2.8 2.8 0 0 0 0 5.6Z' },
];

export default function CareerNetworkVisual() {
  const reduce = useReducedMotion();
  const [active, setActive] = useState(4);
  const width = 920;
  const height = 430;
  const points = useMemo(() => STAGES.map((_, i) => {
    const x = 110 + i * 175;
    const y = [270, 185, 245, 150, 210][i];
    return { x, y };
  }), []);

  const pathD = useMemo(() => points.map((p, i) => {
    if (i === 0) return `M ${p.x} ${p.y}`;
    const prev = points[i - 1];
    const mx = (prev.x + p.x) / 2;
    return `C ${mx} ${prev.y}, ${mx} ${p.y}, ${p.x} ${p.y}`;
  }).join(' '), [points]);

  return (
    <div className="hero-visual-frame hero-journey-visual" aria-label="Career journey visualization from education to target career">
      <div className="hero-journey-head">
        <span className="hero-journey-kicker">Your career journey</span>
        <p>See how education, skills, experience, and learning connect to a target role.</p>
      </div>
      <div className="hero-journey-stage">
        <svg viewBox={`0 0 ${width} ${height}`} className="hero-journey-svg" role="img" aria-label="Career journey path">
          <defs>
            <linearGradient id="journeyLine" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#93c5fd" />
              <stop offset="100%" stopColor="#2563eb" />
            </linearGradient>
            <linearGradient id="journeyGlow" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#bfdbfe" stopOpacity="0.0" />
              <stop offset="50%" stopColor="#60a5fa" stopOpacity="0.9" />
              <stop offset="100%" stopColor="#bfdbfe" stopOpacity="0.0" />
            </linearGradient>
            <filter id="softGlow"><feGaussianBlur stdDeviation="2.5" result="blur" /><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          </defs>

          {/* subtle background grid */}
          <g stroke="#e8f1fb" strokeWidth="1">
            {[80, 160, 240, 320].map((y) => <line key={y} x1="40" y1={y} x2="880" y2={y} />)}
          </g>

          {/* base path */}
          <path d={pathD} fill="none" stroke="#dbeafe" strokeWidth="6" strokeLinecap="round" />
          {/* animated progress path */}
          <motion.path
            d={pathD}
            fill="none"
            stroke="url(#journeyLine)"
            strokeWidth="4"
            strokeLinecap="round"
            initial={reduce ? false : { pathLength: 0 }}
            animate={{ pathLength: 1 }}
            transition={{ duration: 1.6, ease: 'easeInOut' }}
          />

          {/* moving light indicator */}
          {!reduce && (
            <circle r="6" fill="#60a5fa" filter="url(#softGlow)">
              <animateMotion dur="4.5s" repeatCount="indefinite" path={pathD} />
            </circle>
          )}
          {!reduce && (
            <circle r="2.5" fill="#ffffff">
              <animateMotion dur="4.5s" repeatCount="indefinite" path={pathD} />
            </circle>
          )}

          {points.map((p, i) => {
            const stage = STAGES[i];
            const isActive = i === active;
            const isTarget = i === STAGES.length - 1;
            const cardW = 132;
            const cardH = 74;
            const cardX = p.x - cardW / 2;
            const cardY = p.y - (i % 2 === 0 ? 128 : -54);
            const anchorY = i % 2 === 0 ? cardY + cardH : cardY;
            return (
              <g key={stage.key} onMouseEnter={() => setActive(i)} onFocus={() => setActive(i)} tabIndex={0} style={{ cursor: 'pointer' }}>
                <line x1={p.x} y1={p.y} x2={p.x} y2={anchorY} stroke={isActive ? '#93c5fd' : '#dbe7f5'} strokeWidth="1.5" strokeDasharray="4 4" />
                <motion.circle cx={p.x} cy={p.y} r={isActive ? 18 : 14} fill={isTarget ? '#eff6ff' : '#ffffff'} stroke={isActive || isTarget ? '#2563eb' : '#93c5fd'} strokeWidth={isActive ? 2.5 : 2}
                  initial={reduce ? false : { scale: 0.8, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} transition={{ delay: 0.2 + i * 0.08, duration: 0.35 }} />
                <circle cx={p.x} cy={p.y} r="5" fill={isTarget ? '#2563eb' : '#60a5fa'} />
                <motion.g initial={reduce ? false : { opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.25 + i * 0.1, duration: 0.45 }}>
                  <rect x={cardX} y={cardY} rx="14" ry="14" width={cardW} height={cardH}
                    fill={isActive ? '#1d4ed8' : '#ffffff'} stroke={isActive ? '#1d4ed8' : '#d7e5f5'} strokeWidth="1.5"
                    filter={isActive ? 'url(#softGlow)' : undefined} />
                  <g transform={`translate(${cardX + 12}, ${cardY + 14})`} stroke={isActive ? '#dbeafe' : '#2563eb'} strokeWidth="1.7" fill="none" strokeLinecap="round" strokeLinejoin="round">
                    <path d={stage.icon} transform="scale(0.8)" />
                  </g>
                  <text x={cardX + 42} y={cardY + 30} fontSize="12" fontWeight="800" fill={isActive ? '#ffffff' : '#102a43'} fontFamily="Inter, Arial, sans-serif">{stage.label}</text>
                  <text x={cardX + 14} y={cardY + 52} fontSize="9.5" fill={isActive ? '#dbeafe' : '#64748b'} fontFamily="Inter, Arial, sans-serif">{stage.detail}</text>
                </motion.g>
              </g>
            );
          })}
        </svg>
      </div>
      <div className="hero-journey-steps" aria-label="Journey stages">
        {STAGES.map((stage, i) => (
          <button key={stage.key} type="button" className={`hero-journey-step${i === active ? ' active' : ''}`} onMouseEnter={() => setActive(i)} onFocus={() => setActive(i)} onClick={() => setActive(i)}>
            <span className="hero-journey-step-num">{i + 1}</span>
            <span>{stage.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
