from pathlib import Path
p = Path('frontend/src/index.css')
s = p.read_text(encoding='utf-8')
old = """  .auth-showcase-visual { min-height: 340px; }
  .auth-brain-stage { min-height: 360px; height: 400px; border-radius: 18px; }
  .auth-brain-caption { font-size: 0.72rem; white-space: normal; border-radius: 14px; width: auto; }
  .brain-icon-badge-label { display: none; }
  .brain-icon-badge { padding: 7px; }"""
new = """  .auth-showcase-visual { min-height: 280px; }
  .auth-photo-stage { min-height: 300px; height: 320px; border-radius: 18px; }
  .auth-photo-image { object-position: center 35%; }"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
