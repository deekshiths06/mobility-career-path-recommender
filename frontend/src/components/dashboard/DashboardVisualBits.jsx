export function CourseVisual({ title }) {
  const t = (title || '').toLowerCase();
  const kind = t.includes('data') || t.includes('sql') ? 'data' : t.includes('cloud') ? 'cloud' : t.includes('design') ? 'design' : 'learn';
  return (
    <div className={`course-visual course-visual-${kind}`} aria-hidden="true">
      <svg viewBox="0 0 220 90" preserveAspectRatio="none">
        <defs>
          <linearGradient id={`cg-${kind}`} x1="0" x2="1">
            <stop offset="0%" stopColor="#dbeafe" />
            <stop offset="100%" stopColor="#eff6ff" />
          </linearGradient>
        </defs>
        <rect x="0" y="0" width="220" height="90" fill={`url(#cg-${kind})`} />
        <circle cx="176" cy="20" r="34" fill="#bfdbfe" opacity="0.45" />
        <circle cx="24" cy="76" r="28" fill="#93c5fd" opacity="0.18" />
        {kind === 'data' && (<g stroke="#2563eb" strokeWidth="1.8" fill="none"><rect x="24" y="22" width="54" height="40" rx="6" /><path d="M24 34h54M42 34v28M60 34v28" /><path d="M96 58l12-16 12 8 18-24" /><circle cx="96" cy="58" r="2.5" fill="#2563eb"/><circle cx="108" cy="42" r="2.5" fill="#2563eb"/><circle cx="120" cy="50" r="2.5" fill="#2563eb"/><circle cx="138" cy="26" r="2.5" fill="#2563eb"/></g>)}
        {kind === 'cloud' && (<g stroke="#2563eb" strokeWidth="1.8" fill="none"><path d="M62 58h52a12 12 0 0 0 0-24 16 16 0 0 0-31-4A13 13 0 0 0 62 58z" /><path d="M92 44v-16M86 34l6-6 6 6M132 60v10M56 60v10" /></g>)}
        {kind === 'design' && (<g stroke="#2563eb" strokeWidth="1.8" fill="none"><rect x="30" y="20" width="58" height="42" rx="6" /><circle cx="51" cy="37" r="7" /><path d="M30 54l18-14 12 10 10-8 18 12" /><path d="M108 30h34M108 42h24M108 54h18" /></g>)}
        {kind === 'learn' && (<g stroke="#2563eb" strokeWidth="1.8" fill="none"><path d="M34 28l34-10 34 10-34 10-34-10z" /><path d="M46 34v14c0 0 10 8 22 8s22-8 22-8V34" /><path d="M102 28v18" /><circle cx="102" cy="50" r="3" /></g>)}
      </svg>
    </div>
  );
}
