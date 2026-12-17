from pathlib import Path
p = Path('frontend/src/index.css')
s = p.read_text(encoding='utf-8')
old = """@media (max-width: 720px) {
  .hero-proof { flex-direction: column; align-items: flex-start; gap: 10px; }
  .hero-live-badge { font-size: 0.72rem; }
  .use-case-body, .auth-showcase, .auth-card { padding: 1.5rem; }
  .contribution-grid { grid-template-columns: 1fr; }
  .auth-student-stage { min-height: 280px; padding: 8px 6px 0; }
  .auth-thought { position: static; margin: 6px 6px 0 0; white-space: normal; display: inline-flex; }
  .auth-thought::after, .auth-thought-connectors { display: none; }
  .auth-student-visual { display: flex; flex-wrap: wrap; }
  .auth-visual-caption { width: 100%; order: 3; }
  .profile-type-switch { flex-direction: column; align-items: stretch; }
  .dashboard-welcome-overlay { padding: 14px; }
  .dashboard-welcome-visual { min-height: 240px; }
  .dashboard-welcome-copy h2 { font-size: 1.8rem; }
}"""
new = """@media (max-width: 720px) {
  .hero-proof { flex-direction: column; align-items: flex-start; gap: 10px; }
  .hero-live-badge { font-size: 0.72rem; }
  .use-case-body, .auth-showcase, .auth-card { padding: 1.5rem; }
  .contribution-grid { grid-template-columns: 1fr; }
  .auth-showcase-visual { min-height: 340px; }
  .auth-brain-stage { min-height: 360px; height: 400px; border-radius: 18px; }
  .auth-brain-caption { font-size: 0.72rem; white-space: normal; border-radius: 14px; width: auto; }
  .brain-icon-badge-label { display: none; }
  .brain-icon-badge { padding: 7px; }
  .profile-type-switch { flex-direction: column; align-items: stretch; }
  .dashboard-welcome-overlay { padding: 14px; }
  .dashboard-welcome-visual { min-height: 240px; }
  .dashboard-welcome-copy h2 { font-size: 1.8rem; }
}"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
