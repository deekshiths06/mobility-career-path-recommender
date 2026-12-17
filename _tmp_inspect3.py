from pathlib import Path
s=Path('backend/app/schemas.py').read_text(encoding='utf-8', errors='replace')
out=[]
for name in ['BUDGET_BANDS','LEARNING_DURATIONS']:
    start=s.find(name)
    end=s.find(')', start)+1
    out.append(name + " = " + s[start:end][:500])
Path('_tmp_out.txt').write_text('\n\n'.join(out), encoding='utf-8')
print('ok')
