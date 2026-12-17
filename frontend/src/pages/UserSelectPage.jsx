import { Navigate, useNavigate } from 'react-router-dom';
import heroImage from '../assets/hero.png';
import Icon from '../components/Icon';
import RemoteImage from '../components/RemoteImage';
import { useAuth } from '../hooks/useAuth';
import { saveProfile, loadProfile } from '../utils/storage';

const roleOptions = [
  {
    type: 'Student',
    icon: 'graduation-cap',
    image: '/images/student-indian.jpg',
    imageAlt: 'Indian students learning in a classroom setting',
    description: 'Explore career goals, understand eligibility, and identify skills to build before entering the workforce.',
  },
  {
    type: 'Employee',
    icon: 'briefcase',
    image: '/images/employee-indian.jpg',
    imageAlt: 'Indian professionals working in a modern corporate office',
    description: 'Plan a career transition with skill-gap analysis, A* pathway, and transparent training recommendations.',
  },
];

export default function UserSelectPage({ initialUserType }) {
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
  }

  return (
    <div className="page section">
      <div className="container narrow">
        <p className="eyebrow">Step 1 of 3 · Choose your path</p>
        <h1>Who are you planning for?</h1>
        <p className="lead">Choose the workflow that matches your current stage. You can switch later from the profile form.</p>
        <div className="choice-grid">
          {roleOptions.map((option) => (
            <button
              type="button"
              key={option.type}
              className="choice-card choice-card-rich"
              onClick={() => selectType(option.type)}
            >
              <div className="choice-image">
                <RemoteImage src={option.image} fallback={heroImage} alt={option.imageAlt} />
              </div>
              <div className="choice-body">
                <span className="choice-icon"><Icon name={option.icon} size={28} /></span>
                <h2>{option.type}</h2>
                <p>{option.description}</p>
                <span className="choice-action">
                  Continue as {option.type} <Icon name="arrow-right" size={17} />
                </span>
              </div>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
