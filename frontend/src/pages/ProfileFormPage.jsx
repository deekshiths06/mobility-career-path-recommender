import { useEffect, useMemo, useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { AnimatePresence, motion, useReducedMotion } from 'motion/react';
import Icon from '../components/Icon';
import LoadingState from '../components/LoadingState';
import StatusBanner from '../components/StatusBanner';
import {
  BudgetFields,
  ComboboxField,
  FieldGroup,
  ListField,
  LocationGroup,
  RadioGroup,
  ReviewList,
  TextField,
} from '../components/ProfileFields';
import { useAuth } from '../hooks/useAuth';
import { api } from '../services/api';
import {
  ACADEMIC_LEVELS,
  HIGHER_EDUCATION_INTERESTS,
  INDIAN_STATES,
  JOB_INTERNSHIP_PREFERENCES,
  OTHER_OPTION,
  USER_TYPES,
} from '../utils/constants';
import {
  asText,
  buildProfilePayload,
  careerSuggestions,
  isCatalogCareer,
  isDatasetCareer,
  createInitialForm,
  errorSectionKeys,
  locationMetadata,
  locationParent,
  normalizeLocations,
  normalizeProfileOptions,
  optionsForField,
  resolveOther,
  reviewItems,
  validateProfile,
} from '../utils/profileSchema';
import { clearRecommendation, loadProfile, saveProfile, saveRecommendation } from '../utils/storage';

const MAX_VALUES = {
  languages_known: 30,
  subjects_of_interest: 20,
  research_interests: 20,
  management_skills: 20,
  training_completed: 20,
  projects_handled: 20,
  areas_of_expertise: 20,
  skills_to_improve: 30,
  sector_interests: 36,
  career_interests: 30,
  technical_skills: 30,
  soft_skills: 30,
  professional_skills: 30,
  certifications: 30,
  custom_skills: 30,
  custom_qualifications: 20,
  online_courses: 20,
  internships: 20,
  projects: 20,
  research_work: 20,
  volunteering: 20,
  achievements: 20,
  extracurricular_activities: 20,
  interests: 20,
  past_jobs_internships: 20,
  skills_gained: 30,
};

const ALWAYS_EDUCATION_FIELDS = [
  'highest_qualification',
  'academic_stream',
  'institution',
  'completion_status',
  'grade_cgpa_percentage',
  'grade_scale',
  'current_academic_level',
];

const SECTIONS = [
  { key: 'personal', label: 'Personal Information', icon: 'user' },
  { key: 'education', label: 'Education / Employment Information', icon: 'graduation-cap' },
  { key: 'skills', label: 'Skills and Qualifications', icon: 'code' },
  { key: 'interests', label: 'Sector and Career Interests', icon: 'sparkles' },
  { key: 'target', label: 'Target Career', icon: 'target' },
  { key: 'budget', label: 'Learning Budget and Preferences', icon: 'wallet' },
];

const SECTION_FIELDS = {
  personal: ['user_type', 'full_name', 'email', 'age', 'gender', 'gender_custom', 'state', 'state_custom', 'district', 'district_custom', 'city', 'city_custom', 'location', 'location_custom', 'willing_to_relocate'],
  education: ['education_level', 'highest_qualification', 'other_qualification', 'board', 'board_custom', 'class_grade', 'academic_stream', 'other_specialization', 'institution', 'grade_cgpa_percentage', 'employment_status', 'current_industry', 'job_title', 'years_experience', 'highest_degree'],
  skills: ['technical_skills', 'soft_skills', 'professional_skills', 'certifications', 'custom_skills', 'custom_qualifications', 'online_courses', 'internships', 'projects', 'research_work', 'volunteering', 'achievements', 'extracurricular_activities', 'interests', 'past_jobs_internships', 'skills_gained'],
  interests: ['sector_interests', 'career_interests', 'preferred_work_style', 'other_work_style', 'work_type_interest', 'other_work_type', 'mobility_goal', 'skills_to_improve'],
  target: ['preferred_sector', 'other_sector', 'target_career', 'closest_target_career', 'custom_target_career', 'desired_state', 'desired_state_custom', 'desired_district', 'desired_district_custom', 'desired_city', 'desired_city_custom', 'desired_location', 'desired_location_custom'],
  budget: ['budget_band', 'budget_amount', 'budget_custom_amount', 'budget_period', 'budget_preferred_duration', 'budget_course_preference', 'budget_mode'],
};

function emptyLocationOptions() {
  return {
    current: { states: INDIAN_STATES, districts: [], cities: [] },
    desired: { states: INDIAN_STATES, districts: [], cities: [] },
  };
}

function educationFieldKeys(options, level) {
  const levels = Array.isArray(options?.educationLevels) ? options.educationLevels : [];
  const match = levels.find((item) => asText(item?.label) === asText(level));
  const fields = Array.isArray(match?.fields) ? match.fields : [];
  if (!fields.length) return null;
  return fields.map((item) => asText(item?.key)).filter(Boolean);
}

function pickErrors(errors, keys) {
  return keys.reduce((result, key) => {
    if (errors[key]) result[key] = errors[key];
    return result;
  }, {});
}

function FormSection({ section, index, children, previous, next }) {
  return (
    <section className="card form-section">
      <div className="section-title">
        <span className="section-icon"><Icon name={section.icon} size={22} /></span>
        <div>
          <h2>{index + 1}. {section.label}</h2>
          <p>{index + 1} of {SECTIONS.length}. Complete this step to continue.</p>
        </div>
      </div>
      {children}
      {(previous || next) && (
        <div className="section-nav">
          {previous ? (
            <button type="button" className="btn btn-ghost btn-small" onClick={previous}>
              <Icon name="arrow-left" size={16} /> Back
            </button>
          ) : <span />}
          {next && (
            <button type="button" className="btn btn-secondary btn-small" onClick={next}>
              Continue <Icon name="arrow-right" size={16} />
            </button>
          )}
        </div>
      )}
    </section>
  );
}

export default function ProfileFormPage({ guest = false }) {
  const reduce = useReducedMotion();
  const { user, updateUserType } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const isGuest = guest || location.pathname === '/quick-profile';
  const fallbackOptions = useMemo(() => normalizeProfileOptions(null), []);
  const [form, setForm] = useState(() => createInitialForm(loadProfile(), user?.user_type));
  const [profileHydrated, setProfileHydrated] = useState(!user || isGuest);
  const [hasSavedProfile, setHasSavedProfile] = useState(false);
  const [options, setOptions] = useState(fallbackOptions);
  const [careers, setCareers] = useState(fallbackOptions.careers);
  const [catalogLoading, setCatalogLoading] = useState(true);
  const [catalogNote, setCatalogNote] = useState('');
  const [catalogRetry, setCatalogRetry] = useState(0);
  const [locationOptions, setLocationOptions] = useState(emptyLocationOptions);
  const [locationMeta, setLocationMeta] = useState({});
  const [locationLoading, setLocationLoading] = useState(true);
  const [showAllEducation, setShowAllEducation] = useState(false);
  const [errors, setErrors] = useState({});
  const [submitting, setSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState(null);
  const [activeStep, setActiveStep] = useState(0);
  const [switchingType, setSwitchingType] = useState(false);
  const [switchStatus, setSwitchStatus] = useState(null);

  useEffect(() => {
    if (!profileHydrated) return;
    saveProfile(form);
  }, [form, profileHydrated]);

  useEffect(() => {
    if (!user || isGuest) return undefined;
    let active = true;
    api.getMyProfile()
      .then((data) => {
        if (!active) return;
        const saved = data?.profile;
        if (saved && typeof saved === 'object' && Object.keys(saved).length > 0) {
          setForm(createInitialForm(saved, user.user_type));
          setHasSavedProfile(Boolean(saved.target_career));
        }
        setProfileHydrated(true);
      })
      .catch(() => {
        if (active) setProfileHydrated(true);
      });
    return () => { active = false; };
  }, [user, isGuest]);

  useEffect(() => {
    let active = true;

    Promise.allSettled([api.getProfileOptions(), api.getCareers()]).then(([optionResult, careerResult]) => {
      if (!active) return;
      const nextOptions = optionResult.status === 'fulfilled'
        ? normalizeProfileOptions(optionResult.value)
        : fallbackOptions;
      setOptions(nextOptions);
      if (nextOptions.careers.length) setCareers(nextOptions.careers);
      else if (careerResult.status === 'fulfilled' && Array.isArray(careerResult.value?.careers) && careerResult.value.careers.length) {
        setCareers(careerResult.value.careers);
      } else {
        setCareers(fallbackOptions.careers);
        setCatalogNote('Career and profile options are unavailable right now. Built-in choices are shown.');
      }
      if (optionResult.status === 'rejected') {
        setCatalogNote('Some profile options are unavailable. You can still type your own answer.');
      }
      setCatalogLoading(false);
    });

    return () => { active = false; };
  }, [catalogRetry, fallbackOptions]);

  useEffect(() => {
    let active = true;
    api.getLocations('states')
      .then((data) => {
        if (!active) return;
        setLocationOptions((current) => ({
          ...current,
          current: { ...current.current, states: normalizeLocations(data) },
          desired: { ...current.desired, states: normalizeLocations(data) },
        }));
        setLocationMeta(locationMetadata(data));
        setLocationLoading(false);
      })
      .catch(() => {
        if (active) {
          // Keep fallback state list and allow manual typing.
          setLocationLoading(false);
        }
      });
    return () => { active = false; };
  }, []);

  const locationKeys = useMemo(() => [
    {
      key: 'current',
      state: form.state,
      stateCustom: form.state_custom,
      district: form.district,
      districtCustom: form.district_custom,
    },
    {
      key: 'desired',
      state: form.desired_state,
      stateCustom: form.desired_state_custom,
      district: form.desired_district,
      districtCustom: form.desired_district_custom,
    },
  ], [
    form.state,
    form.state_custom,
    form.district,
    form.district_custom,
    form.desired_state,
    form.desired_state_custom,
    form.desired_district,
    form.desired_district_custom,
  ]);

  useEffect(() => {
    let active = true;

    const loadGroup = async (group) => {
      const state = resolveOther(group.state, group.stateCustom);
      const district = resolveOther(group.district, group.districtCustom);
      if (!state) return { key: group.key, districts: [], cities: [] };

      let districts = [];
      let cities = [];
      try {
        districts = normalizeLocations(await api.getLocations('districts', state));
      } catch {
        districts = [];
      }
      try {
        cities = normalizeLocations(await api.getLocations('cities', locationParent('cities', state, district)));
      } catch {
        cities = [];
      }
      return { key: group.key, districts, cities };
    };

    Promise.all(locationKeys.map(loadGroup)).then((entries) => {
      if (!active) return;
      setLocationOptions((current) => entries.reduce((result, entry) => ({
        ...result,
        [entry.key]: {
          ...current[entry.key],
          districts: entry.districts,
          cities: entry.cities,
        },
      }), current));
      // Field-level guidance is shown in LocationGroup; avoid a global warning.
    });

    return () => { active = false; };
  }, [locationKeys]);

  const goToStep = (index) => {
    const bounded = Math.min(Math.max(index, 0), SECTIONS.length - 1);
    setActiveStep(bounded);
    if (typeof window !== 'undefined') window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const setField = (name, value) => {
    setForm((previous) => ({ ...previous, [name]: value }));
    setErrors((previous) => {
      if (!previous[name]) return previous;
      const next = { ...previous };
      delete next[name];
      return next;
    });
    setSubmitStatus(null);
  };

  const setBudgetField = (name, value) => {
    setForm((previous) => ({
      ...previous,
      learning_budget: { ...previous.learning_budget, [name]: value },
    }));
    setErrors((previous) => {
      const key = name === 'band' ? 'budget_band' : name === 'custom_amount' ? 'budget_custom_amount' : `budget_${name}`;
      if (!previous[key]) return previous;
      const next = { ...previous };
      delete next[key];
      return next;
    });
    setSubmitStatus(null);
  };

  const onLocationChange = (name, value) => {
    setForm((previous) => {
      const next = { ...previous, [name]: value };
      const match = /^(desired_)?(state|district|city)(?:_custom)?$/.exec(name);
      if (!match) return next;
      const prefix = match[1] || '';
      if (match[2] === 'state') {
        [`${prefix}district`, `${prefix}district_custom`, `${prefix}city`, `${prefix}city_custom`].forEach((key) => {
          next[key] = '';
        });
      }
      if (match[2] === 'district') {
        [`${prefix}city`, `${prefix}city_custom`].forEach((key) => {
          next[key] = '';
        });
      }
      return next;
    });
    setErrors((previous) => (previous[name] ? { ...previous, [name]: '' } : previous));
    setSubmitStatus(null);
  };

  const changeUserType = (userType) => {
    if (user?.user_type && user.user_type !== userType) return;
    setForm((previous) => ({
      ...previous,
      user_type: userType,
      current_academic_level: ACADEMIC_LEVELS.includes(previous.current_academic_level)
        ? previous.current_academic_level
        : '',
    }));
    setErrors({});
    setSubmitStatus(null);
  };

  const educationVisible = (key) => {
    if (showAllEducation) return true;
    const keys = educationFieldKeys(options, form.education_level);
    if (!keys) return true;
    return keys.includes(key) || ALWAYS_EDUCATION_FIELDS.includes(key);
  };

  const fieldOptions = (key) => optionsForField(options, key, form);

  const retryCatalog = () => {
    setCatalogLoading(true);
    setCatalogNote('');
    setCatalogRetry((value) => value + 1);
  };

  const handleProfileTypeSwitch = async () => {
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

  const handleContinue = () => {
    const allErrors = validateProfile(form, options, careers);
    const stepErrors = pickErrors(allErrors, SECTION_FIELDS[SECTIONS[activeStep].key]);
    setErrors(stepErrors);
    const count = Object.keys(stepErrors).length;
    if (count) {
      setSubmitStatus({
        type: 'error',
        title: 'Check this step',
        message: `${count} field${count === 1 ? '' : 's'} need attention before continuing.`,
      });
      return;
    }
    setSubmitStatus(null);
    goToStep(activeStep + 1);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitStatus(null);
    const nextErrors = validateProfile(form, options, careers);
    setErrors(nextErrors);

    if (Object.keys(nextErrors).length > 0) {
      const affected = errorSectionKeys(nextErrors, form.user_type);
      const stepIndex = SECTIONS.findIndex((section) => affected.includes(section.key));
      if (stepIndex >= 0) goToStep(stepIndex);
      const count = Object.keys(nextErrors).length;
      setSubmitStatus({
        type: 'error',
        title: 'Please review your profile',
        message: `${count} field${count === 1 ? '' : 's'} need attention before submission.`,
      });
      return;
    }

    const payload = buildProfilePayload(form, options);
    clearRecommendation();
    saveProfile(payload);
    setSubmitting(true);

    try {
      let result = null;
      let syncMessage = '';

      if (user) {
        try {
          await api.saveMyProfile(payload);
          try {
            result = await api.saveMyRecommendations();
            syncMessage = ' Your profile and recommendations were saved to your account.';
          } catch {
            result = await api.recommend(payload);
            syncMessage = ' Your profile was saved. Your recommendations were generated for this browser.';
          }
        } catch {
          result = await api.recommend(payload);
          syncMessage = ' Your profile was saved in this browser. We could not sync it to your account right now.';
        }
      } else {
        result = await api.recommend(payload);
        syncMessage = ' Log in to save this profile and its results to your account.';
      }

      if (!result || typeof result !== 'object' || Object.keys(result).length === 0) {
        throw new Error('We could not create your recommendations. Please try again.');
      }

      setHasSavedProfile(true);
      saveRecommendation(result, payload);
      navigate(isGuest ? '/results' : '/dashboard', {
        replace: true,
        state: {
          profileSubmitted: true,
          targetCareer: payload.custom_target_career || payload.target_career,
          syncMessage,
          savedToAccount: Boolean(user),
        },
      });
    } catch (err) {
      setSubmitStatus({
        type: 'error',
        title: 'We could not save your profile',
        message: err.message || 'Please review your details and try again.',
      });
    } finally {
      setSubmitting(false);
    }
  };

  const inputProps = { form, options, errors, onChange: setField };
  const isStudent = form.user_type === 'Student';
  const accountLink = user ? '/select-user' : '/register';
  const resultPath = isGuest ? '/results' : '/dashboard';
  const suggestion = careerSuggestions(options, form);
  const activeSection = SECTIONS[activeStep];

  const renderPersonal = () => (
    <>
      <div className="user-type-grid" role="group" aria-label="Profile type">
        {USER_TYPES.map((userType) => (
          <button
            key={userType}
            type="button"
            className={`user-type-card${form.user_type === userType ? ' selected' : ''}`}
            aria-pressed={form.user_type === userType}
            disabled={Boolean(user?.user_type) && user.user_type !== userType}
            onClick={() => changeUserType(userType)}
          >
            <span className="user-type-icon"><Icon name={userType === 'Student' ? 'graduation-cap' : 'briefcase'} size={20} /></span>
            <span>
              <strong>{userType}</strong>
              <small>{userType === 'Student' ? 'Plan your first move and skills to build.' : 'Plan a transition from your current role.'}</small>
            </span>
          </button>
        ))}
      </div>
      {errors.user_type && <p className="field-error" role="alert">{errors.user_type}</p>}
      <div className="form-grid">
        <TextField id="full_name" label="Full name" value={form.full_name} onChange={setField} error={errors.full_name} autoComplete="name" required />
        <TextField id="email" label="Email address" type="email" value={form.email} onChange={setField} error={errors.email} autoComplete="email" required />
        <TextField id="age" label="Age" type="number" min="16" max="100" value={form.age} onChange={setField} error={errors.age} required help="Accepted range: 16 to 100." />
        <TextField id="date_of_birth" label="Date of birth" type="date" value={form.date_of_birth} onChange={setField} />
        <ComboboxField id="gender" label="Gender" value={form.gender} options={fieldOptions('gender')} onChange={setField} error={errors.gender} customKey="gender_custom" customValue={form.gender_custom} customError={errors.gender_custom} />
      </div>
      <RadioGroup name="willing_to_relocate" label="Willing to relocate" value={form.willing_to_relocate} onChange={setField} error={errors.willing_to_relocate} required />
      <ListField name="languages_known" label="Languages known" max={MAX_VALUES.languages_known} {...inputProps} help="Type or choose up to 30 languages." />
      <LocationGroup
        prefix=""
        title="Current location"
        values={form}
        options={{ states: locationOptions.current.states, districts: locationOptions.current.districts, cities: locationOptions.current.cities }}
        errors={errors}
        onChange={onLocationChange}
        loading={locationLoading}
        metadata={locationMeta}
      />
      {isGuest && (
        <p className="dashboard-note">
          You can generate results without an account. <Link to="/login" className="text-link">Log in</Link> to save them later.
        </p>
      )}
    </>
  );

  const renderEducation = () => (
    <>
      {isStudent && (
        <div className="form-grid">
          <ComboboxField id="education_level" label="Education level" value={form.education_level} options={fieldOptions('education_level')} onChange={setField} error={errors.education_level} required />
          <ComboboxField id="highest_qualification" label="Highest qualification / degree type" value={form.highest_qualification} options={fieldOptions('highest_qualification')} onChange={setField} error={errors.highest_qualification} customKey="other_qualification" customValue={form.other_qualification} customError={errors.other_qualification} />
        </div>
      )}
      {!isStudent && (
        <>
          <FieldGroup title="Current employment" description="Employees can enter any Indian industry, not only IT.">
            <ComboboxField id="employment_status" label="Employment status" value={form.employment_status} options={fieldOptions('employment_status')} onChange={setField} error={errors.employment_status} required />
            <ComboboxField id="current_industry" label="Current industry" value={form.current_industry} options={fieldOptions('current_industry')} onChange={setField} error={errors.current_industry} required />
            <TextField id="job_title" label="Current job title" value={form.job_title} onChange={setField} error={errors.job_title} required />
            <TextField id="department" label="Department" value={form.department} onChange={setField} />
            <TextField id="years_experience" label="Years of experience" type="number" min="0" max="60" step="0.5" value={form.years_experience} onChange={setField} error={errors.years_experience} required />
            <TextField id="organization" label="Organization" value={form.organization} onChange={setField} />
            <TextField id="employment_location" label="Employment location" value={form.employment_location} onChange={setField} />
            <ComboboxField id="employment_type" label="Employment type" value={form.employment_type} options={fieldOptions('employment_type')} onChange={setField} />
            <ComboboxField id="career_level" label="Career level" value={form.career_level} options={fieldOptions('career_level')} onChange={setField} />
          </FieldGroup>
          <FieldGroup title="Education summary" description="Employees only need a short education summary. Certifications and training are added in the next step.">
            <ComboboxField id="highest_degree" label="Highest educational qualification" value={form.highest_degree} options={fieldOptions('highest_qualification')} onChange={setField} error={errors.highest_degree} required />
            <ComboboxField id="academic_stream" label="Degree / field of study" value={form.academic_stream} options={fieldOptions('academic_stream')} onChange={setField} customKey="other_specialization" customValue={form.other_specialization} customError={errors.other_specialization} />
            <ComboboxField id="specialization" label="Specialization" value={form.specialization} options={fieldOptions('specialization')} onChange={setField} />
            <TextField id="institution" label="Institution" value={form.institution} onChange={setField} />
          </FieldGroup>
          <FieldGroup title="Work history (optional)">
            <ListField name="management_skills" label="Management skills" max={MAX_VALUES.management_skills} {...inputProps} />
            <ListField name="training_completed" label="Training completed" max={MAX_VALUES.training_completed} {...inputProps} />
            <ListField name="projects_handled" label="Projects handled" max={MAX_VALUES.projects_handled} {...inputProps} />
            <ListField name="areas_of_expertise" label="Areas of expertise" max={MAX_VALUES.areas_of_expertise} {...inputProps} />
          </FieldGroup>
        </>
      )}
      {isStudent && (
        <>
          <button type="button" className="btn btn-ghost btn-small" onClick={() => setShowAllEducation((value) => !value)}>
            {showAllEducation ? 'Show level-specific fields only' : 'Show all education fields'}
          </button>
          <FieldGroup title="Education details" description="Only fields relevant to your selected level are shown unless you open all fields.">
            {educationVisible('board') && <ComboboxField id="board" label="Board" value={form.board} options={fieldOptions('board')} onChange={setField} error={errors.board} customKey="board_custom" customValue={form.board_custom} customError={errors.board_custom} />}
            {educationVisible('class_grade') && <ComboboxField id="class_grade" label="Class / grade" value={form.class_grade} options={fieldOptions('class_grade')} onChange={setField} />}
            {educationVisible('academic_stream') && <ComboboxField id="academic_stream" label="Academic stream / field of study" value={form.academic_stream} options={fieldOptions('academic_stream')} onChange={setField} customKey="other_specialization" customValue={form.other_specialization} customError={errors.other_specialization} />}
            {educationVisible('diploma_discipline') && <ComboboxField id="diploma_discipline" label="Diploma discipline" value={form.diploma_discipline} options={fieldOptions('diploma_discipline')} onChange={setField} />}
            {educationVisible('iti_trade') && <ComboboxField id="iti_trade" label="ITI trade" value={form.iti_trade} options={fieldOptions('iti_trade')} onChange={setField} />}
            {educationVisible('certification_name') && <ComboboxField id="certification_name" label="Vocational certification" value={form.certification_name} options={fieldOptions('certification_name')} onChange={setField} />}
            {educationVisible('specialization') && <ComboboxField id="specialization" label="Specialization / branch" value={form.specialization} options={fieldOptions('specialization')} onChange={setField} />}
            {educationVisible('institution') && <TextField id="institution" label="Institution" value={form.institution} onChange={setField} />}
            {educationVisible('research_field') && <ComboboxField id="research_field" label="Research field" value={form.research_field} options={fieldOptions('research_field')} onChange={setField} />}
            {educationVisible('current_year') && <ComboboxField id="current_year" label="Current year" value={form.current_year} options={fieldOptions('current_year')} onChange={setField} />}
            {educationVisible('graduation_year') && <TextField id="graduation_year" label="Graduation year" value={form.graduation_year} onChange={setField} />}
            {educationVisible('completion_status') && <ComboboxField id="completion_status" label="Completion status" value={form.completion_status} options={fieldOptions('completion_status')} onChange={setField} />}
            {educationVisible('grade_cgpa_percentage') && <TextField id="grade_cgpa_percentage" label="Grade / CGPA / percentage" type="number" min="0" max="100" step="0.01" value={form.grade_cgpa_percentage} onChange={setField} error={errors.grade_cgpa_percentage} />}
            {educationVisible('grade_scale') && <ComboboxField id="grade_scale" label="Grade scale" value={form.grade_scale} options={fieldOptions('grade_scale')} onChange={setField} />}
            {educationVisible('current_academic_level') && <ComboboxField id="current_academic_level" label="Current academic level" value={form.current_academic_level} options={ACADEMIC_LEVELS} onChange={setField} />}
          </FieldGroup>
          {educationVisible('subjects_of_interest') && <ListField name="subjects_of_interest" label="Subjects of interest" max={MAX_VALUES.subjects_of_interest} {...inputProps} />}
          {educationVisible('research_interests') && <ListField name="research_interests" label="Research interests" max={MAX_VALUES.research_interests} {...inputProps} />}
        </>
      )}
    </>
  );

  const renderSkills = () => (
    <>
      <ListField name="professional_skills" label="Professional skills" max={MAX_VALUES.professional_skills} {...inputProps} help="Add skills such as project management, client handling, or documentation." />
      <ListField name="technical_skills" label="Technical skills" max={MAX_VALUES.technical_skills} {...inputProps} help="Suggestions update from the sectors selected in the next step." />
      <ListField name="soft_skills" label="Soft skills" max={MAX_VALUES.soft_skills} {...inputProps} />
      <ListField name="certifications" label="Certifications and training" max={MAX_VALUES.certifications} {...inputProps} help="Relevant certifications or training. Optional." />
      <ListField name="custom_skills" label="Other skills" max={MAX_VALUES.custom_skills} {...inputProps} />
      <ListField name="custom_qualifications" label="Other qualifications" max={MAX_VALUES.custom_qualifications} {...inputProps} />
      <details className="optional-details">
        <summary>Additional experience and activities (optional)</summary>
        <ListField name="online_courses" label="Online courses" max={MAX_VALUES.online_courses} {...inputProps} />
        <ListField name="internships" label="Internships" max={MAX_VALUES.internships} {...inputProps} />
        <ListField name="projects" label="Projects" max={MAX_VALUES.projects} {...inputProps} />
        <ListField name="research_work" label="Research work" max={MAX_VALUES.research_work} {...inputProps} />
        <ListField name="volunteering" label="Volunteering" max={MAX_VALUES.volunteering} {...inputProps} />
        <ListField name="achievements" label="Achievements" max={MAX_VALUES.achievements} {...inputProps} />
        <ListField name="extracurricular_activities" label="Extracurricular activities" max={MAX_VALUES.extracurricular_activities} {...inputProps} />
        <ListField name="interests" label="Other interests" max={MAX_VALUES.interests} {...inputProps} />
        <ListField name="past_jobs_internships" label="Past jobs and internships" max={MAX_VALUES.past_jobs_internships} {...inputProps} />
        <ListField name="skills_gained" label="Skills gained" max={MAX_VALUES.skills_gained} {...inputProps} />
      </details>
    </>
  );

  const renderInterests = () => (
    <>
      <ListField
        name="sector_interests"
        label="Sector interests"
        max={MAX_VALUES.sector_interests}
        {...inputProps}
        help="Select all sectors that interest you. Type or choose Other / Not listed if your sector is not shown."
      />
      <ListField
        name="career_interests"
        label="Career interests"
        max={MAX_VALUES.career_interests}
        {...inputProps}
        help={[suggestion.note, suggestion.rolesNote].filter(Boolean).join(' ')}
      />
      <div className="form-grid">
        <ComboboxField id="preferred_work_style" label="Preferred work style" value={form.preferred_work_style} options={fieldOptions('preferred_work_style')} onChange={setField} customKey="other_work_style" customValue={form.other_work_style} customError={errors.other_work_style} />
        <ComboboxField id="work_type_interest" label="Work type interest" value={form.work_type_interest} options={fieldOptions('work_type_interest')} onChange={setField} customKey="other_work_type" customValue={form.other_work_type} customError={errors.other_work_type} />
        {!isStudent && (
          <>
            <ComboboxField id="mobility_goal" label="Mobility goal" value={form.mobility_goal} options={fieldOptions('mobility_goal')} onChange={setField} />
            <ListField name="skills_to_improve" label="Skills to improve" max={MAX_VALUES.skills_to_improve} {...inputProps} />
          </>
        )}
      </div>
      {catalogLoading && <LoadingState label="Loading career options..." />}
      {catalogNote && (
        <div className="catalog-actions">
          <p className="dashboard-note">{catalogNote}</p>
          <button type="button" className="btn btn-secondary" onClick={retryCatalog}>Try again</button>
        </div>
      )}
    </>
  );

  const renderTarget = () => (
    <>
      <div className="form-grid">
        <ComboboxField
          id="preferred_sector"
          label="Primary target sector"
          value={form.preferred_sector}
          options={fieldOptions('preferred_sector')}
          onChange={setField}
          error={errors.preferred_sector}
          customKey="other_sector"
          customValue={form.other_sector}
          customError={errors.other_sector}
          required
          help="Recommendations prefer this sector, but you can still select any target career from any domain."
        />
      </div>
      <LocationGroup
        prefix="desired_"
        title="Desired work location"
        values={form}
        options={{ states: locationOptions.desired.states, districts: locationOptions.desired.districts, cities: locationOptions.desired.cities }}
        errors={errors}
        onChange={onLocationChange}
        loading={locationLoading}
        metadata={locationMeta}
      />
      <ComboboxField
        id="desired_location"
        label="Desired location summary (optional override)"
        value={form.desired_location}
        options={[]}
        onChange={setField}
        error={errors.desired_location}
        customKey="desired_location_custom"
        customValue={form.desired_location_custom}
        customError={errors.desired_location_custom}
        help="Leave blank to use the desired state, district, and city above."
      />
      <div className="career-target-card">
        <ComboboxField
          id="target_career"
          label="Target career"
          value={form.target_career}
          options={fieldOptions('target_career')}
          onChange={setField}
          error={errors.target_career}
          required
          help="Search and select any career (all sectors/education backgrounds allowed). Sector is only a preference, not a restriction. Choose Other / Not listed to type your own."
        />
        {form.target_career === OTHER_OPTION && (
          <TextField id="custom_target_career" label="Custom target career" value={form.custom_target_career} onChange={setField} error={errors.custom_target_career} required placeholder="Type the career you want to pursue" />
        )}
        {!errors.target_career && form.target_career && form.target_career !== OTHER_OPTION && !isDatasetCareer(options, form.target_career) && isCatalogCareer(options, form.target_career) && (
          <p className="field-hint">This career can be saved as your target. Full dataset-based skill/pathway analysis is currently available for dataset-backed careers; unsupported careers will show an honest availability message.</p>
        )}
      </div>
      <div className="form-grid">
        <ComboboxField id="higher_education_interest" label="Higher education interest" value={form.higher_education_interest} options={HIGHER_EDUCATION_INTERESTS} onChange={setField} />
        <ComboboxField id="job_internship_preference" label="Job / internship preference" value={form.job_internship_preference} options={JOB_INTERNSHIP_PREFERENCES} onChange={setField} />
        <TextField id="short_term_goal" label="Short-term goal" value={form.short_term_goal} onChange={setField} />
        <TextField id="long_term_goal" label="Long-term goal" value={form.long_term_goal} onChange={setField} />
      </div>
    </>
  );

  const renderBudget = () => (
    <>
      <BudgetFields budget={form.learning_budget} options={options} errors={errors} onChange={setBudgetField} />
      <details className="optional-details" open>
        <summary>Review your answers</summary>
        <ReviewList items={reviewItems(form)} />
      </details>
      <div className="form-actions">
        <div className="form-actions-left">
          {submitStatus && <StatusBanner type={submitStatus.type} title={submitStatus.title} message={submitStatus.message} />}
          {!submitStatus && <p className="muted">All required fields are marked with an asterisk.</p>}
          {isGuest && !submitStatus && <p className="muted">Guest results are shown at {resultPath}. Log in to save them.</p>}
        </div>
        <div className="form-action-buttons">
          <Link to={accountLink} className="btn btn-ghost"><Icon name="arrow-left" size={16} /> {user ? 'Change role' : 'Create account'}</Link>
          <button type="submit" className="btn btn-primary" disabled={submitting}>
            {submitting
              ? <><span className="spinner" aria-hidden="true" /> Saving...</>
              : <>Save and generate recommendations <Icon name="check-circle" size={17} /></>}
          </button>
        </div>
      </div>
    </>
  );

  const stepMotion = reduce ? {} : { initial: { opacity: 0, y: 14 }, animate: { opacity: 1, y: 0 }, exit: { opacity: 0, y: -10 }, transition: { duration: 0.28, ease: 'easeOut' } };
  const progress = ((activeStep + 1) / SECTIONS.length) * 100;

  const renderActiveSection = () => {
    if (activeSection.key === 'personal') return renderPersonal();
    if (activeSection.key === 'education') return renderEducation();
    if (activeSection.key === 'skills') return renderSkills();
    if (activeSection.key === 'interests') return renderInterests();
    if (activeSection.key === 'target') return renderTarget();
    return renderBudget();
  };

  return (
    <div className="page profile-page">
      <div className="container">
        <header className="profile-header">
          <p className="eyebrow">{hasSavedProfile ? 'Edit profile' : 'Profile builder'} Ã‚Â· {form.user_type}</p>
          <h1>{hasSavedProfile ? 'Edit your' : 'Build your'} {isStudent ? 'student' : 'employee'} profile</h1>
          <p className="lead">
            {hasSavedProfile
              ? 'Update your details and generate a fresh recommendation.'
              : <>Six short steps. You can type a value, pick a suggestion, or use <strong>{OTHER_OPTION}</strong> where your answer is not listed.</>}
          </p>
          <div className="profile-progress">
            <div className="progress-track" role="progressbar" aria-label="Profile completion steps" aria-valuenow={activeStep + 1} aria-valuemin="1" aria-valuemax={SECTIONS.length}>              <motion.div className="progress-fill" initial={false} animate={{ width: `${progress}%` }} transition={reduce ? { duration: 0 } : { duration: 0.35, ease: "easeOut" }} />
            </div>
            <span>Step {activeStep + 1} of {SECTIONS.length}</span>
          </div>
        </header>

        {user && (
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
        )}
        {!profileHydrated && <LoadingState label="Loading your saved profile..." />}
        {catalogLoading && <LoadingState label="Loading available options..." />}

        <div className="profile-layout">
          <aside className="step-rail" aria-label="Profile sections">
            <span className="step-rail-title">Profile sections</span>
            {SECTIONS.map((section, index) => (
              <button
                type="button"
                key={section.key}
                className={`step-rail-item${activeStep === index ? ' active' : ''}`}
                onClick={() => goToStep(index)}
              >
                <span className="step-rail-number">{index + 1}</span>
                <Icon name={section.icon} size={16} />
                {section.label}
              </button>
            ))}
          </aside>

          <form className="profile-form" onSubmit={handleSubmit} noValidate>
            <AnimatePresence mode="wait" initial={false}>
              <motion.div key={activeSection.key} {...stepMotion}>
                <FormSection
                  section={activeSection}
                  index={activeStep}
                  previous={activeStep > 0 ? () => goToStep(activeStep - 1) : null}
                  next={activeStep < SECTIONS.length - 1 ? handleContinue : null}
                >
                  {renderActiveSection()}
                </FormSection>
              </motion.div>
            </AnimatePresence>
            {activeStep < SECTIONS.length - 1 && submitStatus && (
              <StatusBanner type={submitStatus.type} title={submitStatus.title} message={submitStatus.message} />
            )}
          </form>
        </div>
      </div>
    </div>
  );
}











