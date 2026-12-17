from pathlib import Path
p=Path('frontend/src/index.css')
s=p.read_text(encoding='utf-8')
start = s.find('.auth-page-3d .auth-showcase-3d {')
end = s.find("/* Dashboard welcome overlay */")
if start == -1 or end == -1:
    print('NOT FOUND', start, end)
else:
    new = r"""/* Auth student visual (replaces 3D auth scene) */
.auth-page-student .auth-showcase-student {
  background:
    radial-gradient(900px 520px at 70% 18%, rgba(86, 150, 235, 0.28), transparent 62%),
    radial-gradient(520px 360px at 18% 82%, rgba(60, 170, 170, 0.14), transparent 60%),
    linear-gradient(165deg, #102f5f 0%, #0f2d59 45%, #091d3b 100%);
  border: 1px solid rgba(110, 160, 230, 0.16);
  overflow: hidden;
  gap: 1.25rem;
}
.auth-page-student .auth-showcase-student .eyebrow { color: #8fc5ff; }
.auth-page-student .auth-showcase-student h1 { color: #f4f8ff; }
.auth-page-student .auth-showcase-student .lead { color: #c8daef; max-width: 38rem; }
.auth-page-student .auth-points li { color: #dbeafc; }
.auth-page-student .auth-points .icon { color: #7fd3a6; }
.auth-page-student .auth-back { color: #b9d4f2; }
.auth-page-student .auth-back:hover { color: #ffffff; }
.auth-showcase-visual { position: relative; width: 100%; margin: 4px 0; }
.auth-student-visual { position: relative; width: 100%; }
.auth-student-stage {
  position: relative;
  width: 100%;
  min-height: 420px;
  border-radius: 22px;
  overflow: visible;
  background:
    radial-gradient(ellipse 75% 55% at 55% 35%, rgba(90, 150, 230, 0.28), transparent 70%),
    radial-gradient(ellipse 50% 35% at 50% 90%, rgba(10, 30, 60, 0.6), transparent 70%),
    linear-gradient(180deg, #163a6b 0%, #0c2346 100%);
  border: 1px solid rgba(120, 170, 235, 0.2);
  box-shadow: inset 0 0 0 1px rgba(255,255,255,0.04), 0 18px 44px rgba(0,0,0,0.22);
  padding: 10px 10px 0;
}
.auth-student-svg { display: block; width: 100%; height: auto; max-height: 480px; margin: 0 auto; }
.auth-student-glow { position: absolute; border-radius: 50%; filter: blur(30px); pointer-events: none; }
.auth-student-glow-a { width: 220px; height: 220px; right: 10%; top: 8%; background: rgba(120, 180, 255, 0.22); }
.auth-student-glow-b { width: 180px; height: 180px; left: 8%; bottom: 10%; background: rgba(90, 200, 190, 0.12); }
.auth-thought {
  position: absolute;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 9px 14px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.96);
  color: #133a66;
  font-size: 0.76rem;
  font-weight: 700;
  line-height: 1.2;
  box-shadow: 0 10px 24px rgba(5, 18, 40, 0.22);
  border: 1px solid rgba(150, 195, 245, 0.55);
  white-space: nowrap;
  z-index: 3;
}
.auth-thought::after {
  content: '';
  position: absolute;
  bottom: -7px;
  left: 22px;
  width: 14px;
  height: 14px;
  background: rgba(255, 255, 255, 0.96);
  border-right: 1px solid rgba(150, 195, 245, 0.45);
  border-bottom: 1px solid rgba(150, 195, 245, 0.45);
  transform: rotate(45deg);
  border-radius: 2px;
}
.auth-thought-2::after, .auth-thought-4::after { left: auto; right: 22px; }
.auth-thought-icon {
  width: 24px; height: 24px; border-radius: 999px;
  display: inline-flex; align-items: center; justify-content: center;
  background: #e8f2ff; color: #2a6ec0; flex-shrink: 0;
}
.auth-thought-connectors {
  position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1;
}
.auth-visual-caption {
  margin-top: 12px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #cfe1f7;
  font-size: 0.85rem;
  font-weight: 600;
}
.auth-visual-caption .icon { color: #8fc5ff; }
.auth-page-student .auth-card { box-shadow: 0 20px 60px rgba(16, 42, 67, 0.1); }

/* profile type switch */
.profile-type-switch {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
  padding: 20px 22px;
  margin-bottom: 18px;
  background: linear-gradient(180deg, #f7fbff 0%, #eef5fd 100%);
  border: 1px solid #cfe0f5;
  border-radius: 16px;
  box-shadow: var(--shadow-sm);
}
.profile-type-switch h2 { display: flex; align-items: center; gap: 10px; margin: 6px 0 6px; color: #173a62; font-size: 1.35rem; }
.profile-type-switch .muted { max-width: 48rem; }
.profile-type-switch .btn { flex-shrink: 0; }

"""
    s = s[:start] + new + s[end:]
    p.write_text(s, encoding='utf-8')
    print('ok')
