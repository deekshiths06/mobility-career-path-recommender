from pathlib import Path
p=Path('frontend/src/index.css')
s=p.read_text(encoding='utf-8')
s=s.replace("""  .auth-scene-frame { min-height: 260px; height: 280px; }
  .dashboard-welcome-overlay { padding: 14px; }
  .dashboard-welcome-visual { min-height: 240px; }
  .dashboard-welcome-copy h2 { font-size: 1.8rem; }""",
"""  .auth-student-stage { min-height: 280px; padding: 8px 6px 0; }
  .auth-thought { position: static; margin: 6px 6px 0 0; white-space: normal; display: inline-flex; }
  .auth-thought::after, .auth-thought-connectors { display: none; }
  .auth-student-visual { display: flex; flex-wrap: wrap; }
  .auth-visual-caption { width: 100%; order: 3; }
  .profile-type-switch { flex-direction: column; align-items: stretch; }
  .dashboard-welcome-overlay { padding: 14px; }
  .dashboard-welcome-visual { min-height: 240px; }
  .dashboard-welcome-copy h2 { font-size: 1.8rem; }""")
# also remove old prominent frame rules
s=s.replace(""".auth-scene-frame-prominent { min-height: 420px; height: min(52vh, 500px); }
.auth-scene-intro {
  position: absolute;
  top: 20px; left: 20px; right: 20px;
  max-width: 320px;
  padding: 12px 16px;
  border-radius: 14px;
  background: rgba(8, 22, 46, 0.62);
  border: 1px solid rgba(140, 190, 255, 0.28);
  color: #eef6ff;
  backdrop-filter: blur(10px);
  z-index: 3;
  pointer-events: none;
}
.auth-scene-intro-kicker {
  display: inline-flex; align-items: center; gap: 8px;
  font-size: 0.7rem; font-weight: 800; letter-spacing: 0.1em; text-transform: uppercase;
  color: #9fd2ff;
}
.auth-scene-intro strong { display: block; margin-top: 6px; font-size: 1.05rem; line-height: 1.3; letter-spacing: -0.01em; }
.auth-scene-live {
  position: absolute;
  right: 16px; bottom: 16px;
  display: inline-flex; align-items: center; gap: 8px;
  padding: 8px 12px;
  border-radius: 999px;
  background: rgba(10, 28, 56, 0.72);
  border: 1px solid rgba(130, 185, 255, 0.24);
  color: #d5e8fb;
  font-size: 0.72rem;
  font-weight: 700;
  backdrop-filter: blur(8px);
  z-index: 2;
}
.auth-scene-live .dot { width: 7px; height: 7px; border-radius: 50%; background: #6ee7a0; box-shadow: 0 0 0 4px rgba(110,231,160,0.16); animation: pulse 1.8s ease-in-out infinite; }""", "")
s=s.replace("""@media (max-width: 720px) {
  .hero-proof { flex-direction: column; align-items: flex-start; gap: 10px; }
  .hero-live-badge { font-size: 0.72rem; }
  .use-case-body, .auth-showcase, .auth-card { padding: 1.5rem; }
  .contribution-grid { grid-template-columns: 1fr; }
  .auth-scene-frame-prominent { min-height: 320px; height: 340px; }
  .auth-scene-intro { max-width: 260px; top: 14px; left: 14px; right: 14px; }
  .auth-scene-live { display: none; }
}""", """@media (max-width: 720px) {
  .hero-proof { flex-direction: column; align-items: flex-start; gap: 10px; }
  .hero-live-badge { font-size: 0.72rem; }
  .use-case-body, .auth-showcase, .auth-card { padding: 1.5rem; }
  .contribution-grid { grid-template-columns: 1fr; }
}""")
p.write_text(s, encoding='utf-8')
print('ok')
