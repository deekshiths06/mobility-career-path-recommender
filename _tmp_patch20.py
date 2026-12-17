from pathlib import Path
p = Path('frontend/src/index.css')
s = p.read_text(encoding='utf-8')
old = r"""/* Auth student visual (replaces 3D auth scene) */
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
.auth-showcase-visual { position: relative; width: 100%; margin: 4px 0; min-height: 420px; display: flex; flex-direction: column; justify-content: flex-end; }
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
.auth-page-student .auth-card { box-shadow: 0 20px 60px rgba(16, 42, 67, 0.1); }"""
if old not in s:
    print('NOT FOUND')
    raise SystemExit(1)
new = r"""/* Auth brain visual (replaces previous student illustration) */
.auth-page-student .auth-showcase-student {
  background:
    radial-gradient(900px 520px at 58% 32%, rgba(58, 170, 255, 0.26), transparent 62%),
    radial-gradient(520px 360px at 20% 82%, rgba(92, 110, 255, 0.16), transparent 60%),
    linear-gradient(165deg, #0c2448 0%, #0a2042 45%, #07162f 100%);
  border: 1px solid rgba(110, 170, 240, 0.18);
  overflow: hidden;
  gap: 1.1rem;
}
.auth-page-student .auth-showcase-student .eyebrow { color: #8fd2ff; }
.auth-page-student .auth-showcase-student h1 { color: #f4f9ff; }
.auth-page-student .auth-showcase-student .lead { color: #c9dbf1; max-width: 38rem; }
.auth-page-student .auth-points li { color: #deebfb; }
.auth-page-student .auth-points .icon { color: #72e0c4; }
.auth-page-student .auth-back { color: #bdd6f4; }
.auth-page-student .auth-back:hover { color: #ffffff; }
.auth-showcase-visual { position: relative; width: 100%; margin: 2px 0; min-height: 460px; display: flex; flex-direction: column; justify-content: flex-end; }
.auth-student-visual { position: relative; width: 100%; }
.auth-student-glow { position: absolute; border-radius: 50%; filter: blur(34px); pointer-events: none; }
.auth-student-glow-a { width: 260px; height: 260px; right: 8%; top: 10%; background: rgba(70, 180, 255, 0.28); }
.auth-student-glow-b { width: 220px; height: 220px; left: 10%; bottom: 8%; background: rgba(110, 120, 255, 0.16); }
.auth-brain-stage {
  position: relative;
  width: 100%;
  min-height: 500px;
  height: min(56vh, 560px);
  border-radius: 24px;
  overflow: hidden;
  background:
    radial-gradient(ellipse 70% 55% at 52% 38%, rgba(74, 185, 255, 0.30), transparent 68%),
    radial-gradient(ellipse 45% 30% at 50% 82%, rgba(40, 100, 200, 0.22), transparent 70%),
    linear-gradient(180deg, #112d59 0%, #091c39 100%);
  border: 1px solid rgba(120, 185, 255, 0.22);
  box-shadow: inset 0 0 0 1px rgba(255,255,255,0.04), 0 22px 52px rgba(0,0,0,0.28);
}
.auth-brain-canvas { position: absolute; inset: 0; }
.auth-brain-fallback {
  position: absolute; inset: 0;
  background:
    radial-gradient(220px 180px at 50% 38%, rgba(120, 225, 255, 0.75), rgba(45, 140, 255, 0.25) 35%, rgba(20, 60, 130, 0.0) 70%),
    radial-gradient(380px 220px at 50% 88%, rgba(80, 140, 255, 0.22), transparent 72%),
    linear-gradient(180deg, #102a52, #081a35);
}
.auth-brain-fallback-core {
  position: absolute; left: 50%; top: 36%; width: 220px; height: 180px; transform: translate(-50%, -50%);
  border-radius: 55% 55% 48% 48%;
  background: radial-gradient(circle at 35% 35%, #baf2ff, #58c8ff 35%, #2472d8 70%, #123a72 100%);
  box-shadow: 0 0 40px rgba(90, 200, 255, 0.8), 0 0 120px rgba(70, 150, 255, 0.45);
}
.auth-brain-fallback-static .auth-brain-fallback-core { box-shadow: 0 0 30px rgba(90, 200, 255, 0.55), 0 0 80px rgba(70, 150, 255, 0.28); }
.auth-brain-caption {
  position: absolute;
  left: 18px; right: 18px; bottom: 16px;
  display: inline-flex; align-items: center; gap: 10px;
  padding: 10px 14px;
  border-radius: 999px;
  background: rgba(7, 22, 46, 0.62);
  border: 1px solid rgba(130, 190, 255, 0.24);
  color: #dcedff;
  font-size: 0.8rem;
  font-weight: 700;
  backdrop-filter: blur(8px);
  z-index: 3;
  width: fit-content;
  max-width: calc(100% - 36px);
}
.auth-brain-caption-dot {
  width: 8px; height: 8px; border-radius: 50%; background: #63dcff;
  box-shadow: 0 0 0 4px rgba(99,220,255,0.14), 0 0 16px rgba(99,220,255,0.9);
  flex-shrink: 0;
}
.brain-icon-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  border-radius: 999px;
  background: rgba(7, 24, 50, 0.72);
  border: 1px solid color-mix(in srgb, var(--brain-accent) 55%, rgba(255,255,255,0.2));
  color: #eef7ff;
  box-shadow: 0 10px 24px rgba(0,0,0,0.28), 0 0 18px color-mix(in srgb, var(--brain-accent) 28%, transparent);
  backdrop-filter: blur(8px);
  white-space: nowrap;
}
.brain-icon-badge-icon {
  width: 28px; height: 28px; border-radius: 999px;
  display: inline-flex; align-items: center; justify-content: center;
  background: color-mix(in srgb, var(--brain-accent) 18%, rgba(255,255,255,0.06));
  color: var(--brain-accent);
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--brain-accent) 35%, transparent);
  flex-shrink: 0;
}
.brain-icon-badge-label { font-size: 11px; font-weight: 700; letter-spacing: 0.01em; }
.auth-page-student .auth-card { box-shadow: 0 20px 60px rgba(16, 42, 67, 0.1); }"""
p.write_text(s.replace(old, new), encoding='utf-8')
print('ok')
