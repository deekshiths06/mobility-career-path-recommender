from pathlib import Path
# add a small CSS for the prominent frame/intro if any leftovers? no, removed.
# But we also need to make sure the auth visual sits nicely (min height)
p=Path('frontend/src/index.css')
s=p.read_text(encoding='utf-8')
# add min height rule for responsive
if '.auth-showcase-student .auth-showcase-visual' not in s:
    s=s.replace('.auth-showcase-visual { position: relative; width: 100%; margin: 4px 0; }',
""".auth-showcase-visual { position: relative; width: 100%; margin: 4px 0; min-height: 420px; display: flex; flex-direction: column; justify-content: flex-end; }""")
    p.write_text(s, encoding='utf-8')
    print('ok')
else:
    print('already')
