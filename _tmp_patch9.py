from pathlib import Path
p=Path('frontend/src/pages/ProfileFormPage.jsx')
s=p.read_text(encoding='utf-8')
old = """  const { user } = useAuth();"""
new = """  const { user, updateUserType } = useAuth();"""
assert old in s
s=s.replace(old,new,1)
old2 = """  const [submitting, setSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState(null);
  const [activeStep, setActiveStep] = useState(0);"""
new2 = """  const [submitting, setSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState(null);
  const [activeStep, setActiveStep] = useState(0);
  const [switchingType, setSwitchingType] = useState(false);
  const [switchStatus, setSwitchStatus] = useState(null);"""
assert old2 in s
s=s.replace(old2,new2,1)
old3 = """  const handleContinue = () => {"""
new3 = """  const handleProfileTypeSwitch = async () => {
    if (!user || !updateUserType) return;
    const nextType = user.user_type === 'Student' ? 'Employee' : 'Student';
    if (!window.confirm(`Switch your profile from ${user.user_type} to ${nextType}? Your education, experience, skills, qualifications, and preferences will be preserved.`)) return;
    setSwitchingType(true);
    setSwitchStatus(null);
    try {
      const updated = await updateUserType(nextType);
      setForm((previous) => ({
        ...previous,
        user_type: updated.user_type,
        current_academic_level: updated.user_type === 'Employee'
          ? (previous.current_academic_level === 'Student' || !previous.current_academic_level ? 'Working Professional' : previous.current_academic_level)
          : (previous.current_academic_level === 'Working Professional' ? 'Student' : previous.current_academic_level),
      }));
      setErrors({});
      setSwitchStatus({ type: 'success', title: `Switched to ${updated.user_type}`, message: 'Your profile type was updated and saved to your account. Your existing details were preserved. Generate a fresh recommendation to refresh your workspace.' });
    } catch (err) {
      setSwitchStatus({ type: 'error', title: 'Profile type was not changed', message: err.message || 'The server could not update your profile type. Please try again.' });
    } finally {
      setSwitchingType(false);
    }
  };

  const handleContinue = () => {"""
assert old3 in s
s=s.replace(old3,new3,1)
old4 = """        {catalogNote && (
          <StatusBanner type="warning" title="Some options may be limited" message={catalogNote} />
        )}"""
new4 = """        {user && (
          <div className="profile-type-switch">
            <div>
              <p className="eyebrow">Current profile type</p>
              <h2><Icon name={user.user_type === 'Student' ? 'graduation-cap' : 'briefcase'} size={20} /> {user.user_type}</h2>
              <p className="muted">Switching updates your account and all profile-based recommendations. Your saved details stay with you.</p>
            </div>
            <button type="button" className="btn btn-secondary" onClick={handleProfileTypeSwitch} disabled={switchingType || !profileHydrated}>
              {switchingType ? <><span className="spinner" aria-hidden="true" /> Switching...</> : <>Switch to {user.user_type === 'Student' ? 'Employee' : 'Student'} <Icon name="arrow-right" size={16} /></>}
            </button>
          </div>
        )}
        {switchStatus && <StatusBanner type={switchStatus.type} title={switchStatus.title} message={switchStatus.message} />}
        {catalogNote && (
          <StatusBanner type="warning" title="Some options may be limited" message={catalogNote} />
        )}"""
assert old4 in s
s=s.replace(old4,new4,1)
p.write_text(s, encoding='utf-8')
print('ok')
