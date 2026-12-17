from pathlib import Path
s=Path('backend/app/schemas.py').read_text(encoding='utf-8')
for i,line in enumerate(s.splitlines(),1):
    if 'BUDGET_BANDS' in line or 'LEARNING_DURATIONS' in line or 'preferred_duration' in line:
        print(f'{i}:{line}')
