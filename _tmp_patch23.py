from pathlib import Path
p = Path('frontend/src/index.css')
s = p.read_text(encoding='utf-8')
old = """  .auth-student-stage { min-height: 280px; padding: 8px 6px 0; }
  .auth-thought { position: static; margin: 6px 6px 0 0; white-space: normal; display: inline-flex; }
  .auth-thought::after, .auth-thought-connectors { display: none; }
  .auth-student-visual { display: flex; flex-wrap: wrap; }
  .auth-visual-caption { width: 100%; order: 3; }"""
new = """  .auth-showcase-visual { min-height: 340px; }
  .auth-brain-stage { min-height: 360px; height: 400px; border-radius: 18px; }
  .auth-brain-caption { font-size: 0.72rem; white-space: normal; border-radius: 14px; width: auto; }
  .brain-icon-badge-label { display: none; }
  .brain-icon-badge { padding: 7px; }"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
