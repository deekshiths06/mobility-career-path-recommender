from pathlib import Path
s=Path('backend/app/schemas.py').read_text(encoding='utf-8', errors='replace')
for name in ['BUDGET_BANDS','LEARNING_DURATIONS']:
    start=s.find(name)
    end=s.find(')', start)+1
    print(name,'=',s[start:end][:500])
    print()
