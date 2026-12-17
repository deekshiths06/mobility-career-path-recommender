from pathlib import Path
p=Path('frontend/src/pages/UserSelectPage.jsx')
s=p.read_text(encoding='utf-8')
old = """export default function UserSelectPage({ initialUserType }) {
  const navigate = useNavigate();
  const { user } = useAuth();
  const existing = loadProfile();
  const accountType = user?.user_type;
  const requestedType = accountType || initialUserType;
  const isRoleStart = requestedType === 'Student' || requestedType === 'Employee';

  const selectType = (userType) => {
    saveProfile({ ...(existing || {}), user_type: accountType || userType });
    navigate('/profile');
  };

  if (isRoleStart) {
    saveProfile({ ...(existing || {}), user_type: requestedType });
    return <Navigate to="/profile" replace />;
  }"""
new = """export default function UserSelectPage({ initialUserType }) {
  const navigate = useNavigate();
  const { user } = useAuth();
  const existing = loadProfile();
  const accountType = user?.user_type;
  const requestedType = accountType || initialUserType;
  const isRoleStart = requestedType === 'Student' || requestedType === 'Employee';

  const selectType = (userType) => {
    saveProfile({ ...(existing || {}), user_type: accountType || userType });
    navigate('/profile');
  };

  if (user) {
    return <Navigate to="/profile" replace />;
  }

  if (isRoleStart) {
    saveProfile({ ...(existing || {}), user_type: requestedType });
    return <Navigate to="/profile" replace />;
  }"""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old,new), encoding='utf-8')
    print('ok')
