import { useId } from 'react';

export default function VisualIllustration({ className = '' }) {
  const uid = useId().replace(/:/g, '');
  const bg = `illustration-bg-${uid}`;
  const glow = `illustration-glow-${uid}`;
  const glass = `illustration-glass-${uid}`;
  const accent = `illustration-accent-${uid}`;
  const grid = `illustration-grid-${uid}`;

  return (
    <svg
      className={`visual-illustration ${className}`.trim()}
      viewBox="0 0 600 520"
      role="presentation"
      aria-hidden="true"
      focusable="false"
    >
      <defs>
        <linearGradient id={bg} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#101b3d" />
          <stop offset="55%" stopColor="#241a63" />
          <stop offset="100%" stopColor="#0b2f4d" />
        </linearGradient>
        <radialGradient id={glow} cx="70%" cy="15%" r="70%">
          <stop offset="0%" stopColor="#5eead4" stopOpacity="0.5" />
          <stop offset="45%" stopColor="#7c3aed" stopOpacity="0.25" />
          <stop offset="100%" stopColor="#0b1229" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={glass} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#ffffff" stopOpacity="0.2" />
          <stop offset="100%" stopColor="#ffffff" stopOpacity="0.06" />
        </linearGradient>
        <linearGradient id={accent} x1="0" y1="1" x2="1" y2="0">
          <stop offset="0%" stopColor="#22d3ee" />
          <stop offset="100%" stopColor="#a78bfa" />
        </linearGradient>
        <pattern id={grid} width="34" height="34" patternUnits="userSpaceOnUse">
          <path d="M34 0H0v34" fill="none" stroke="#ffffff" strokeOpacity="0.07" strokeWidth="1" />
        </pattern>
      </defs>

      <rect x="8" y="8" width="584" height="504" rx="38" fill={`url(#${bg})`} />
      <rect x="8" y="8" width="584" height="504" rx="38" fill={`url(#${glow})`} />
      <rect x="8" y="8" width="584" height="504" rx="38" fill={`url(#${grid})`} />

      <circle cx="506" cy="96" r="78" fill="#22d3ee" fillOpacity="0.08" />
      <circle cx="86" cy="442" r="96" fill="#8b5cf6" fillOpacity="0.1" />

      <g transform="rotate(-4 250 250)">
        <rect x="66" y="112" width="368" height="282" rx="26" fill={`url(#${glass})`} stroke="#ffffff" strokeOpacity="0.18" />
        <rect x="92" y="142" width="116" height="9" rx="4.5" fill="#ffffff" fillOpacity="0.82" />
        <rect x="92" y="162" width="74" height="7" rx="3.5" fill="#a5b4fc" fillOpacity="0.8" />
        <rect x="350" y="140" width="58" height="24" rx="12" fill="#34d399" fillOpacity="0.2" stroke="#34d399" strokeOpacity="0.5" />
        <circle cx="365" cy="152" r="4" fill="#34d399" />
        <rect x="374" y="150" width="26" height="4" rx="2" fill="#a7f3d0" fillOpacity="0.9" />

        <path d="M112 246h268" stroke="#ffffff" strokeOpacity="0.22" strokeWidth="3" strokeDasharray="7 9" />
        <path d="M112 246c46 0 62-48 112-48s64 48 112 48 52-36 76-36" fill="none" stroke={`url(#${accent})`} strokeWidth="5" strokeLinecap="round" />
        <circle cx="112" cy="246" r="16" fill="#0f172a" stroke="#22d3ee" strokeWidth="4" />
        <circle cx="224" cy="198" r="16" fill="#171a4a" stroke="#a78bfa" strokeWidth="4" />
        <circle cx="336" cy="246" r="16" fill="#062f36" stroke="#34d399" strokeWidth="4" />
        <circle cx="412" cy="210" r="6" fill="#ffffff" fillOpacity="0.85" />

        <rect x="92" y="294" width="190" height="8" rx="4" fill="#ffffff" fillOpacity="0.45" />
        <rect x="92" y="314" width="134" height="8" rx="4" fill="#ffffff" fillOpacity="0.25" />
        <rect x="92" y="334" width="162" height="8" rx="4" fill="#ffffff" fillOpacity="0.25" />

        <rect x="92" y="366" width="282" height="1" fill="#ffffff" fillOpacity="0.12" />
        <rect x="92" y="382" width="38" height="7" rx="3.5" fill="#22d3ee" fillOpacity="0.8" />
        <rect x="138" y="382" width="56" height="7" rx="3.5" fill="#a78bfa" fillOpacity="0.8" />
        <rect x="202" y="382" width="44" height="7" rx="3.5" fill="#34d399" fillOpacity="0.8" />
      </g>

      <g transform="rotate(6 460 122)">
        <rect x="362" y="48" width="196" height="142" rx="22" fill={`url(#${glass})`} stroke="#ffffff" strokeOpacity="0.2" />
        <rect x="386" y="74" width="92" height="8" rx="4" fill="#ffffff" fillOpacity="0.75" />
        <circle cx="417" cy="126" r="32" fill="none" stroke="#ffffff" strokeOpacity="0.12" strokeWidth="10" />
        <path d="M417 94a32 32 0 0 1 27 47" fill="none" stroke={`url(#${accent})`} strokeWidth="10" strokeLinecap="round" />
        <rect x="466" y="106" width="68" height="7" rx="3.5" fill="#ffffff" fillOpacity="0.35" />
        <rect x="466" y="124" width="52" height="7" rx="3.5" fill="#ffffff" fillOpacity="0.22" />
        <rect x="466" y="142" width="62" height="7" rx="3.5" fill="#ffffff" fillOpacity="0.22" />
      </g>

      <g transform="rotate(-5 444 418)">
        <rect x="360" y="356" width="188" height="124" rx="22" fill={`url(#${glass})`} stroke="#ffffff" strokeOpacity="0.2" />
        <rect x="384" y="382" width="76" height="8" rx="4" fill="#ffffff" fillOpacity="0.75" />
        <rect x="384" y="410" width="140" height="10" rx="5" fill="#22d3ee" fillOpacity="0.55" />
        <rect x="384" y="430" width="106" height="10" rx="5" fill="#a78bfa" fillOpacity="0.55" />
        <rect x="384" y="450" width="122" height="10" rx="5" fill="#34d399" fillOpacity="0.55" />
      </g>

      <g fill="#ffffff" fillOpacity="0.8">
        <circle cx="44" cy="88" r="3" />
        <circle cx="560" cy="268" r="3" />
        <circle cx="74" cy="360" r="2" />
        <circle cx="524" cy="456" r="2" />
      </g>
      <path d="M44 76v24M32 88h24M548 256v24M536 268h24" stroke="#a5b4fc" strokeOpacity="0.7" strokeWidth="2" strokeLinecap="round" />
    </svg>
  );
}
