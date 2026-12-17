from pathlib import Path
p=Path('frontend/src/services/api.js')
s=p.read_text(encoding='utf-8')
old = """  me: () => request('/auth/me'),
  logout: () => request('/auth/logout', { method: 'POST' }),"""
new = """  me: () => request('/auth/me'),
  updateMyUserType: (userType) => request('/auth/me/user-type', { method: 'PATCH', body: JSON.stringify({ user_type: userType }) }),
  logout: () => request('/auth/logout', { method: 'POST' }),"""
assert old in s
p.write_text(s.replace(old,new), encoding='utf-8')
print('ok')
