import {
  ACADEMIC_STREAMS,
  BUDGET_BANDS,
  BUDGET_PERIODS,
  CAREER_LEVELS,
  CAREER_PATHS,
  CERTIFICATION_NAMES,
  CERTIFICATIONS,
  CLASS_GRADES,
  COMPLETION_STATUSES,
  COUNTRY,
  COURSE_PREFERENCES,
  CURRENT_YEARS,
  DEGREE_TYPES,
  DIPLOMA_DISCIPLINES,
  EDUCATION_LEVELS,
  EMAIL_PATTERN,
  EMPLOYMENT_STATUSES,
  EMPLOYMENT_TYPES,
  GENDER_OPTIONS,
  GENDERS,
  GRADE_SCALES,
  HIGHER_EDUCATION_INTERESTS,
  INDIAN_STATES,
  INTERESTS,
  ITI_TRADES,
  JOB_INTERNSHIP_PREFERENCES,
  LANGUAGES,
  LEARNING_DURATIONS,
  LEARNING_MODES,
  MOBILITY_GOALS,
  OTHER_OPTION,
  PROFESSIONAL_SKILLS,
  PROFILE_VERSION,
  QUALIFICATIONS,
  SECTORS,
  SKILLS_GAINED,
  SOFT_SKILLS,
  STREAMS,
  SUBJECTS_OF_INTEREST,
  TECHNICAL_SKILLS,
  USER_TYPES,
  WORK_STYLES,
  WORK_TYPES,
} from './constants';

export const ARRAY_FIELDS = [
  'languages_known',
  'subjects_of_interest',
  'research_interests',
  'management_skills',
  'training_completed',
  'projects_handled',
  'areas_of_expertise',
  'skills_to_improve',
  'sector_interests',
  'career_interests',
  'custom_sectors',
  'custom_careers',
  'technical_skills',
  'soft_skills',
  'professional_skills',
  'certifications',
  'custom_skills',
  'custom_qualifications',
  'online_courses',
  'internships',
  'projects',
  'research_work',
  'volunteering',
  'achievements',
  'extracurricular_activities',
  'interests',
  'past_jobs_internships',
  'skills_gained',
];

const REVIEW_FIELDS = [
  'full_name',
  'email',
  'age',
  'gender',
  'country',
  'location',
  'desired_location',
  'willing_to_relocate',
  'education_level',
  'highest_qualification',
  'academic_stream',
  'grade_cgpa_percentage',
  'employment_status',
  'organization',
  'job_title',
  'years_experience',
  'preferred_sector',
  'sector_interests',
  'career_interests',
  'technical_skills',
  'professional_skills',
  'target_career',
  'custom_target_career',
  'learning_budget',
];

export function asText(value) {
  if (typeof value === 'string') return value.trim();
  if (typeof value === 'number' && Number.isFinite(value)) return String(value);
  if (typeof value === 'boolean') return value ? 'true' : 'false';
  return '';
}

export function asArray(value) {
  if (Array.isArray(value)) return value.map(asText).filter(Boolean);
  const text = asText(value);
  return text ? [text] : [];
}

function unique(values) {
  return [...new Set(values.map(asText).filter(Boolean))];
}

function numberString(value) {
  const text = asText(value);
  if (!text) return '';
  const number = Number(text);
  return Number.isFinite(number) ? String(number) : '';
}

function booleanOrEmpty(value) {
  if (typeof value === 'boolean') return value;
  if (value === 'true') return true;
  if (value === 'false') return false;
  return '';
}

function budgetPeriodLabel(value) {
  const text = asText(value).trim();
  if (!text) return '';
  const lowered = text.toLowerCase();
  const mapping = {
    one_time: 'One-time', 'one-time': 'One-time', 'one time': 'One-time', 'one-time learning budget': 'One-time',
    monthly: 'Monthly', 'monthly learning budget': 'Monthly',
    quarterly: 'Quarterly',
    'half-yearly': 'Half-yearly', 'half yearly': 'Half-yearly', half_yearly: 'Half-yearly',
    yearly: 'Yearly', annual: 'Yearly', annually: 'Yearly',
    flexible: '', 'flexible / no fixed budget': '',
  };
  if (Object.prototype.hasOwnProperty.call(mapping, lowered)) return mapping[lowered];
  return BUDGET_PERIODS.includes(text) ? text : text;
}

function coursePreferenceLabel(value) {
  const text = asText(value).trim();
  if (!text) return '';
  const lowered = text.toLowerCase();
  if (lowered === 'free' || lowered === 'free courses' || lowered === 'free courses only') return COURSE_PREFERENCES[0];
  if (lowered === 'paid' || lowered === 'paid courses' || lowered === 'paid courses only') return COURSE_PREFERENCES[1];
  if (lowered === 'both' || lowered === 'both free and paid courses') return COURSE_PREFERENCES[2];
  return COURSE_PREFERENCES.includes(text) ? text : text;
}

function learningModeLabel(value) {
  const text = asText(value).toLowerCase();
  const match = LEARNING_MODES.find((mode) => mode.toLowerCase() === text);
  return match || asText(value);
}

function optionLabels(value, fallback = []) {
  const source = Array.isArray(value) ? value : [];
  const labels = source.map((item) => {
    if (typeof item === 'string') return item;
    if (!item || typeof item !== 'object') return '';
    return asText(item.label || item.name || item.value || item.id);
  });
  return unique(labels.length ? labels : fallback);
}

function optionMap(value, fallback = {}) {
  const result = {};
  const source = value && typeof value === 'object' && !Array.isArray(value) ? value : fallback;
  Object.entries(source).forEach(([key, values]) => {
    result[key] = optionLabels(values, fallback[key] || []);
  });
  return result;
}

export function createEmptyForm(userType = USER_TYPES[0]) {
  return {
    profile_version: PROFILE_VERSION,
    user_type: USER_TYPES.includes(userType) ? userType : USER_TYPES[0],
    full_name: '',
    email: '',
    age: '',
    date_of_birth: '',
    gender: '',
    gender_custom: '',
    country: COUNTRY,
    state: '',
    state_custom: '',
    district: '',
    district_custom: '',
    city: '',
    city_custom: '',
    location: '',
    location_custom: '',
    preferred_state: '',
    preferred_state_custom: '',
    preferred_district: '',
    preferred_district_custom: '',
    preferred_city: '',
    preferred_city_custom: '',
    preferred_location: '',
    preferred_location_custom: '',
    willing_to_relocate: '',
    languages_known: [],
    education_level: '',
    highest_qualification: '',
    other_qualification: '',
    board: '',
    board_custom: '',
    class_grade: '',
    academic_stream: '',
    other_specialization: '',
    subjects_of_interest: [],
    diploma_discipline: '',
    specialization: '',
    iti_trade: '',
    certification_name: '',
    institution: '',
    current_year: '',
    graduation_year: '',
    completion_status: '',
    grade_scale: '',
    grade_cgpa_percentage: '',
    research_field: '',
    research_interests: [],
    stream: '',
    current_academic_level: '',
    employment_status: '',
    current_industry: '',
    organization: '',
    job_title: '',
    job_role: '',
    department: '',
    years_experience: '',
    employment_type: '',
    employment_location: '',
    highest_degree: '',
    management_skills: [],
    training_completed: [],
    projects_handled: [],
    areas_of_expertise: [],
    leadership_experience: '',
    career_level: '',
    target_industry: '',
    desired_state: '',
    desired_state_custom: '',
    desired_district: '',
    desired_district_custom: '',
    desired_city: '',
    desired_city_custom: '',
    desired_location: '',
    desired_location_custom: '',
    mobility_goal: '',
    skills_to_improve: [],
    preferred_sector: '',
    other_sector: '',
    sector_interests: [],
    career_interests: [],
    custom_sectors: [],
    custom_careers: [],
    technical_skills: [],
    soft_skills: [],
    professional_skills: [],
    certifications: [],
    custom_skills: [],
    custom_qualifications: [],
    online_courses: [],
    internships: [],
    projects: [],
    research_work: [],
    volunteering: [],
    achievements: [],
    extracurricular_activities: [],
    interests: [],
    past_jobs_internships: [],
    skills_gained: [],
    fields_of_interest: '',
    other_field_of_interest: '',
    preferred_work_style: '',
    other_work_style: '',
    work_type_interest: '',
    other_work_type: '',
    higher_education_interest: '',
    job_internship_preference: '',
    short_term_goal: '',
    long_term_goal: '',
    target_career: '',
    closest_target_career: '',
    custom_target_career: '',
    learning_budget: {
      band: '',
      amount: '',
      currency: 'INR',
      period: '',
      course_preference: '',
      mode: '',
      custom_amount: '',
      preferred_duration: '',
    },
  };
}

export function createInitialForm(saved, accountType) {
  const source = saved && typeof saved === 'object' && !Array.isArray(saved) ? saved : {};
  const savedType = USER_TYPES.includes(source.user_type) ? source.user_type : '';
  const userType = USER_TYPES.includes(accountType) ? accountType : savedType || USER_TYPES[0];
  const form = createEmptyForm(userType);

  Object.entries(form).forEach(([key, value]) => {
    if (key === 'user_type' || key === 'profile_version') return;
    if (key === 'learning_budget') return;
    if (key === 'willing_to_relocate') {
      form[key] = booleanOrEmpty(source[key]);
      return;
    }
    if (Array.isArray(value)) {
      form[key] = asArray(source[key]);
      return;
    }
    if (typeof value === 'boolean') {
      form[key] = booleanOrEmpty(source[key]);
      return;
    }
    form[key] = asText(source[key]);
  });

  const savedBudget = source.learning_budget && typeof source.learning_budget === 'object' ? source.learning_budget : {};
  form.learning_budget = {
    band: asText(savedBudget.band) || '',
    amount: numberString(savedBudget.amount),
    currency: asText(savedBudget.currency) || 'INR',
    period: budgetPeriodLabel(savedBudget.period),
    course_preference: coursePreferenceLabel(savedBudget.course_preference),
    mode: learningModeLabel(savedBudget.mode),
    custom_amount: numberString(savedBudget.custom_amount),
    preferred_duration: asText(savedBudget.preferred_duration),
  };

  if (!form.state && !form.city && !form.district) {
    const legacyLocation = asText(source.location);
    if (INDIAN_STATES.includes(legacyLocation)) form.state = legacyLocation;
    else if (legacyLocation) form.city = legacyLocation;
  }

  return form;
}

export function normalizeProfileOptions(data) {
  const source = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const sectors = Array.isArray(source.sectors) && source.sectors.length ? source.sectors : SECTORS.map((label) => ({ label, specializations: [], roles: [], skills: [] }));
  const educationLevels = Array.isArray(source.education_levels) && source.education_levels.length ? source.education_levels : EDUCATION_LEVELS.map((label) => ({ label, fields: [] }));
  const degreeGroups = source.degree_types && typeof source.degree_types === 'object' ? source.degree_types : DEGREE_TYPES;
  const careerCatalog = Array.isArray(source.career_catalog) ? source.career_catalog
    .map((item) => {
      if (typeof item === 'string') return { label: item, value: item, sector: 'Other / Interdisciplinary', sector_id: '', keywords: [], dataset_backed: false };
      if (!item || typeof item !== 'object') return null;
      const label = asText(item.label || item.name || item.value);
      if (!label) return null;
      return {
        label,
        value: asText(item.value || label),
        sector: asText(item.sector || 'Other / Interdisciplinary'),
        sector_id: asText(item.sector_id),
        keywords: asArray(item.keywords),
        dataset_backed: Boolean(item.dataset_backed),
      };
    }).filter(Boolean) : [];

  const careerLabels = unique([
    ...careerCatalog.map((item) => item.label),
    ...optionLabels(source.careers, CAREER_PATHS),
  ]);

  return {
    sectors,
    sectorLabels: optionLabels(sectors, SECTORS),
    educationLevels,
    educationLevelLabels: optionLabels(educationLevels, EDUCATION_LEVELS),
    degreeTypes: unique(Object.values(degreeGroups).flat().map(asText).concat(QUALIFICATIONS)),
    specializationsBySector: optionMap(source.specializations_by_sector),
    rolesBySector: optionMap(source.roles_by_sector),
    skillsBySector: optionMap(source.skills_by_sector),
    sectorAliases: source.sector_aliases && typeof source.sector_aliases === 'object' ? source.sector_aliases : {},
    datasetInterestsBySector: optionMap(source.dataset_interests_by_sector),
    sectorCareers: source.sector_careers && typeof source.sector_careers === 'object' ? source.sector_careers : {},
    careerSources: source.career_sources && typeof source.career_sources === 'object' ? source.career_sources : {},
    careerCatalog,
    technicalSkills: optionLabels(source.technical_skills, TECHNICAL_SKILLS),
    softSkills: optionLabels(source.soft_skills, SOFT_SKILLS),
    professionalSkills: optionLabels(source.professional_skills, PROFESSIONAL_SKILLS),
    languages: optionLabels(source.languages, [...LANGUAGES, OTHER_OPTION]),
    certifications: optionLabels(source.certifications, CERTIFICATIONS),
    employmentStatuses: optionLabels(source.employment_statuses, EMPLOYMENT_STATUSES),
    employmentTypes: optionLabels(source.employment_types, EMPLOYMENT_TYPES),
    careerLevels: optionLabels(source.career_levels, [USER_TYPES[0], 'Junior', 'Mid-level', 'Senior', OTHER_OPTION]),
    mobilityGoals: optionLabels(source.mobility_goals, MOBILITY_GOALS),
    genderOptions: optionLabels(source.gender_options, GENDER_OPTIONS.length ? GENDER_OPTIONS : GENDERS),
    learningModes: optionLabels(source.learning_modes, LEARNING_MODES),
    coursePreferences: optionLabels(source.course_preferences, COURSE_PREFERENCES),
    budgetPeriods: optionLabels(source.budget_periods, BUDGET_PERIODS),
    budgetBands: optionLabels(source.budget_bands, BUDGET_BANDS),
    learningDurations: optionLabels(source.learning_durations, LEARNING_DURATIONS),
    careers: careerLabels.length ? careerLabels : CAREER_PATHS,
    datasetCareers: optionLabels(source.dataset_careers, optionLabels(source.careers, CAREER_PATHS)),
    notes: asArray(source.notes),
  };
}

export function normalizeLocations(data) {
  const values = data && Array.isArray(data.values) ? data.values : [];
  return unique(values.map((item) => {
    if (typeof item === 'string') return item;
    if (!item || typeof item !== 'object') return '';
    return item.name || item.district || item.state || item.label || item.value || item.code;
  }));
}

export function locationMetadata(data) {
  const source = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  return {
    country: asText(source.country),
    source: asText(source.source),
    license: asText(source.license),
    snapshot_date: asText(source.snapshot_date),
  };
}

export function locationParent(level, state, district) {
  if (level === 'states') return '';
  if (level === 'districts') return state === OTHER_OPTION ? '' : state;
  if (!state || state === OTHER_OPTION) return '';
  if (district && district !== OTHER_OPTION) return `${state}|${district}`;
  return state;
}

export function resolveOther(value, customValue, fallback = '') {
  if (asText(value) === OTHER_OPTION) return asText(customValue) || fallback;
  return asText(value) || fallback;
}

export function locationText(form, prefix = '') {
  const parts = ['state', 'district', 'city'].map((level) => {
    const key = `${prefix}${level}`;
    const customKey = `${prefix}${level}_custom`;
    return resolveOther(form[key], form[customKey]);
  });
  const derived = parts.filter(Boolean).join(', ');
  const direct = resolveOther(form[`${prefix}location`], form[`${prefix}location_custom`]);
  return direct || derived;
}

function educationLevelConfig(options, label) {
  const levels = Array.isArray(options?.educationLevels) ? options.educationLevels : [];
  return levels.find((item) => asText(item?.label) === asText(label)) || null;
}

function educationFieldOptions(options, label, key) {
  const config = educationLevelConfig(options, label);
  const fields = Array.isArray(config?.fields) ? config.fields : [];
  const field = fields.find((item) => asText(item?.key) === key);
  return optionLabels(field?.options, []);
}

function sectorId(options, label) {
  const text = asText(label).trim().toLowerCase();
  if (!text) return '';
  const sectors = Array.isArray(options?.sectors) ? options.sectors : [];
  const alias = options?.sectorAliases && typeof options.sectorAliases === 'object'
    ? options.sectorAliases[text]
    : '';
  const match = sectors.find((item) => (
    asText(item?.id).toLowerCase() === text
    || asText(item?.label).toLowerCase() === text
    || asText(item?.id) === alias
    || asText(alias) && asText(item?.label).toLowerCase() === asText(alias).toLowerCase()
  ));
  return asText(match?.id) || asText(alias);
}

export function isCatalogSector(options, value) {
  return Boolean(sectorId(options, value));
}

export function isCatalogCareer(options, value) {
  const careers = Array.isArray(options?.careers) && options.careers.length ? options.careers : CAREER_PATHS;
  return careers.includes(asText(value));
}

export function isDatasetCareer(options, value) {
  const careers = Array.isArray(options?.datasetCareers) && options.datasetCareers.length ? options.datasetCareers : [];
  return careers.includes(asText(value));
}

export function careerSuggestions(options, form) {
  const sectorLabel = asArray(form.sector_interests)[0] || asText(form.preferred_sector);
  const id = sectorId(options, sectorLabel);
  const detail = id && options?.sectorCareers && typeof options.sectorCareers === 'object'
    ? options.sectorCareers[id]
    : null;
  const catalogCareers = asArray(detail?.catalog_careers);
  const datasetCareers = asArray(detail?.dataset_careers);
  const suggestedRoles = asArray(detail?.suggested_roles);
  const all = unique([...catalogCareers, ...suggestedRoles, ...datasetCareers]);
  return {
    catalogCareers,
    datasetCareers,
    suggestedRoles,
    hasDatasetCareer: datasetCareers.length > 0,
    note: all.length
      ? `Suggested careers for ${sectorLabel || 'this sector'} (you can still choose any career): ${all.slice(0, 10).join(', ')}${all.length > 10 ? ', ...' : ''}.`
      : 'You can choose any career from the full catalog or type your own target career.',
    rolesNote: '',
  };
}

function sectorOptions(options, label, key) {
  const id = sectorId(options, label);
  const mapKey = key === 'specialization' ? 'specializationsBySector' : key === 'career' ? 'rolesBySector' : 'skillsBySector';
  const map = options?.[mapKey] && typeof options[mapKey] === 'object' ? options[mapKey] : {};
  return optionLabels(map[id], []);
}

export function optionsForField(options, key, form) {
  const fallbackOptions = {
    education_level: options?.educationLevelLabels || EDUCATION_LEVELS,
    highest_qualification: options?.degreeTypes || QUALIFICATIONS,
    board: BOARDS_FALLBACK,
    class_grade: CLASS_GRADES,
    academic_stream: ACADEMIC_STREAMS,
    completion_status: COMPLETION_STATUSES,
    grade_scale: GRADE_SCALES,
    current_year: CURRENT_YEARS,
    diploma_discipline: DIPLOMA_DISCIPLINES,
    iti_trade: ITI_TRADES,
    certification_name: CERTIFICATION_NAMES,
    research_field: [],
    employment_status: options?.employmentStatuses || EMPLOYMENT_STATUSES,
    current_industry: options?.sectorLabels || SECTORS,
    target_industry: options?.sectorLabels || SECTORS,
    professional_skills: options?.professionalSkills || PROFESSIONAL_SKILLS,
    preferred_duration: LEARNING_DURATIONS,
    employment_type: options?.employmentTypes || EMPLOYMENT_TYPES,
    career_level: options?.careerLevels || CAREER_LEVELS,
    mobility_goal: options?.mobilityGoals || MOBILITY_GOALS,
    higher_education_interest: HIGHER_EDUCATION_INTERESTS,
    job_internship_preference: JOB_INTERNSHIP_PREFERENCES,
    gender: options?.genderOptions || GENDER_OPTIONS,
    preferred_sector: options?.sectorLabels || SECTORS,
    target_career: options?.careers || CAREER_PATHS,
    closest_target_career: options?.careers || CAREER_PATHS,
    fields_of_interest: INTERESTS,
    preferred_work_style: WORK_STYLES,
    work_type_interest: WORK_TYPES,
    technical_skills: options?.technicalSkills || TECHNICAL_SKILLS,
    soft_skills: options?.softSkills || SOFT_SKILLS,
    languages_known: options?.languages || [...LANGUAGES, OTHER_OPTION],
    certifications: options?.certifications || CERTIFICATIONS,
    achievements: ACHIEVEMENTS_FALLBACK,
    skills_gained: SKILLS_GAINED,
    learning_budget_band: options?.budgetBands || BUDGET_BANDS,
    learning_budget_period: options?.budgetPeriods || BUDGET_PERIODS,
    learning_budget_course_preference: options?.coursePreferences || COURSE_PREFERENCES,
    learning_budget_mode: options?.learningModes || LEARNING_MODES,
    learning_budget_preferred_duration: options?.learningDurations || LEARNING_DURATIONS,
  };

  if (key === 'subjects_of_interest') {
    return unique([
      ...educationFieldOptions(options, form.education_level, 'subjects_of_interest'),
      ...SUBJECTS_OF_INTEREST,
      OTHER_OPTION,
    ]);
  }
  if (key === 'specialization') {
    return unique([
      ...educationFieldOptions(options, form.education_level, 'specialization'),
      ...sectorOptions(options, form.preferred_sector, 'specialization'),
      ...STREAMS,
      OTHER_OPTION,
    ]);
  }
  if (key === 'career_interests') {
    const suggestions = careerSuggestions(options, form);
    const allCatalog = Array.isArray(options?.careers) ? options.careers : CAREER_PATHS;
    return unique([...suggestions.catalogCareers, ...suggestions.datasetCareers, ...suggestions.suggestedRoles, ...allCatalog, OTHER_OPTION]);
  }
  if (key === 'target_career') {
    const allCatalog = Array.isArray(options?.careers) ? options.careers : CAREER_PATHS;
    const suggestions = careerSuggestions(options, { ...form, sector_interests: [form.preferred_sector || asArray(form.sector_interests)[0]] });
    // Prefer sector suggestions first, but ALWAYS include full catalog (no restriction).
    return unique([...suggestions.catalogCareers, ...suggestions.datasetCareers, ...suggestions.suggestedRoles, ...allCatalog, OTHER_OPTION]);
  }
  if (key === 'sector_interests') {
    return unique([...(options?.sectorLabels || SECTORS), OTHER_OPTION]);
  }
  if (key === 'technical_skills') {
    const id = sectorId(options, asArray(form.sector_interests)[0] || form.preferred_sector);
    return unique([
      ...(id && options?.skillsBySector ? asArray(options.skillsBySector[id]) : []),
      ...TECHNICAL_SKILLS,
      OTHER_OPTION,
    ]);
  }
  if (key === 'skills_to_improve' || key === 'custom_skills') {
    return unique([...(options?.technicalSkills || TECHNICAL_SKILLS), ...(options?.softSkills || SOFT_SKILLS), OTHER_OPTION]);
  }
  if (key === 'management_skills' || key === 'areas_of_expertise') {
    return unique([...(options?.softSkills || SOFT_SKILLS), 'Project Management', 'Team Leadership', OTHER_OPTION]);
  }
  if (key === 'training_completed') {
    return unique([...(options?.certifications || CERTIFICATIONS), ...CERTIFICATION_NAMES, OTHER_OPTION]);
  }
  if (key === 'projects_handled' || key === 'online_courses' || key === 'internships' || key === 'projects') {
    return unique([...CAREER_PATHS, ...(options?.technicalSkills || TECHNICAL_SKILLS), OTHER_OPTION]);
  }

  const values = fallbackOptions[key] || [];
  const needsOther = !Array.isArray(values) || !values.includes(OTHER_OPTION);
  return needsOther ? [...values, OTHER_OPTION] : values;
}

const BOARDS_FALLBACK = ['CBSE', 'ICSE', 'State Board', 'IB', 'Cambridge', OTHER_OPTION];
const ACHIEVEMENTS_FALLBACK = ['Awarded Best Project', 'Employee of the Month', 'Hackathon Winner', 'Published Paper', 'Top Performer', OTHER_OPTION];

function toNumber(value) {
  const text = asText(value);
  if (!text) return null;
  const number = Number(text);
  return Number.isFinite(number) ? number : null;
}

function budgetAmount(band, customAmount) {
  if (band === 'Custom budget') return toNumber(customAmount);
  if (band === 'Free learning only (₹0)') return 0;
  if (band === 'Below ₹1,000') return Math.min(toNumber(customAmount) ?? 999, 999);
  if (band === '₹1,000–₹5,000') return Math.min(Math.max(toNumber(customAmount) ?? 5000, 1000), 5000);
  if (band === '₹5,000–₹10,000') return Math.min(Math.max(toNumber(customAmount) ?? 10000, 5000), 10000);
  if (band === '₹10,000–₹25,000') return Math.min(Math.max(toNumber(customAmount) ?? 25000, 10000), 25000);
  if (band === '₹25,000–₹50,000') return Math.min(Math.max(toNumber(customAmount) ?? 50000, 25000), 50000);
  if (band === 'Above ₹50,000') return Math.max(toNumber(customAmount) ?? 50000, 50000);
  return toNumber(customAmount) ?? 0;
}

function budgetPeriod(period) {
  const text = asText(period).trim();
  if (BUDGET_PERIODS.includes(text)) return text;
  const mapped = budgetPeriodLabel(text);
  return BUDGET_PERIODS.includes(mapped) ? mapped : 'One-time';
}

function coursePreference(preference) {
  const text = asText(preference).trim();
  if (COURSE_PREFERENCES.includes(text)) return text;
  const mapped = coursePreferenceLabel(text);
  return COURSE_PREFERENCES.includes(mapped) ? mapped : 'Both free and paid courses';
}

function deriveFieldOfInterest(options, form) {
  const explicit = resolveOther(form.fields_of_interest, form.other_field_of_interest);
  if (explicit && explicit !== OTHER_OPTION) return explicit;
  const sectorLabel = form.preferred_sector || asArray(form.sector_interests)[0];
  const id = sectorId(options, sectorLabel);
  const interests = id && options?.datasetInterestsBySector ? asArray(options.datasetInterestsBySector[id]) : [];
  const careers = Array.isArray(options?.careers) && options.careers.length ? options.careers : CAREER_PATHS;
  const careerInterest = asArray(form.career_interests).find((item) => careers.includes(item));
  return interests[0] || careerInterest || 'Other';
}

function customInterestEntries(options, form) {
  const sectorValues = asArray(form.sector_interests);
  const careerValues = asArray(form.career_interests);
  const roles = new Set(Object.values(options?.rolesBySector || {}).flat().map(asText).filter(Boolean));
  return {
    custom_sectors: sectorValues.filter((value) => value !== OTHER_OPTION && !isCatalogSector(options, value)),
    custom_careers: careerValues.filter((value) => (
      value !== OTHER_OPTION && !isCatalogCareer(options, value) && !roles.has(value)
    )),
  };
}

export function buildProfilePayload(form, options = null) {
  const budget = form.learning_budget && typeof form.learning_budget === 'object' ? form.learning_budget : createEmptyForm().learning_budget;
  const band = asText(budget.band) || BUDGET_BANDS[0];
  const academicStream = resolveOther(form.academic_stream, form.other_specialization);
  const highestQualification = resolveOther(form.highest_qualification, form.other_qualification, 'Other qualification');
  const preferredSector = resolveOther(form.preferred_sector, form.other_sector, 'Other / Interdisciplinary');
  const typedCustom = asText(form.custom_target_career);
  const targetCareer = asText(form.target_career) === OTHER_OPTION ? typedCustom : asText(form.target_career);
  const studentDefaultLevel = form.user_type === 'Employee' ? 'Working Professional' : 'Student';
  const customEntries = customInterestEntries(options, form);

  return {
    profile_version: PROFILE_VERSION,
    user_type: USER_TYPES.includes(form.user_type) ? form.user_type : USER_TYPES[0],
    full_name: asText(form.full_name) || null,
    email: asText(form.email).toLowerCase() || null,
    age: toNumber(form.age),
    date_of_birth: asText(form.date_of_birth) || null,
    gender: resolveOther(form.gender, form.gender_custom, 'Prefer not to say'),
    country: asText(form.country) || COUNTRY,
    state: resolveOther(form.state, form.state_custom) || null,
    district: resolveOther(form.district, form.district_custom) || null,
    city: resolveOther(form.city, form.city_custom) || null,
    location: locationText(form) || 'Other / Not listed',
    preferred_state: resolveOther(form.desired_state, form.desired_state_custom) || null,
    preferred_district: resolveOther(form.desired_district, form.desired_district_custom) || null,
    preferred_city: resolveOther(form.desired_city, form.desired_city_custom) || null,
    preferred_location: locationText(form, 'desired_') || null,
    willing_to_relocate: form.willing_to_relocate === true,
    languages_known: asArray(form.languages_known),
    education_level: asText(form.education_level) || null,
    highest_qualification: highestQualification,
    other_qualification: asText(form.highest_qualification) === OTHER_OPTION ? asText(form.other_qualification) || null : null,
    board: resolveOther(form.board, form.board_custom) || null,
    class_grade: asText(form.class_grade) || null,
    academic_stream: academicStream || null,
    subjects_of_interest: asArray(form.subjects_of_interest),
    diploma_discipline: asText(form.diploma_discipline) || null,
    specialization: asText(form.specialization) || null,
    iti_trade: asText(form.iti_trade) || null,
    certification_name: asText(form.certification_name) || null,
    institution: asText(form.institution) || null,
    current_year: asText(form.current_year) || null,
    graduation_year: asText(form.graduation_year) || null,
    completion_status: asText(form.completion_status) || null,
    grade_scale: asText(form.grade_scale) || null,
    grade_cgpa_percentage: toNumber(form.grade_cgpa_percentage),
    research_field: asText(form.research_field) || null,
    research_interests: asArray(form.research_interests),
    stream: academicStream || asText(form.specialization) || 'Other',
    current_academic_level: asText(form.current_academic_level) || studentDefaultLevel,
    other_specialization: asText(form.academic_stream) === OTHER_OPTION ? asText(form.other_specialization) || null : null,
    employment_status: asText(form.employment_status) || null,
    current_industry: asText(form.current_industry) || null,
    organization: asText(form.organization) || null,
    job_title: asText(form.job_title) || null,
    job_role: asText(form.job_role) || null,
    department: asText(form.department) || null,
    years_experience: toNumber(form.years_experience),
    employment_type: asText(form.employment_type) || null,
    employment_location: asText(form.employment_location) || null,
    highest_degree: asText(form.highest_degree) || null,
    management_skills: asArray(form.management_skills),
    training_completed: asArray(form.training_completed),
    projects_handled: asArray(form.projects_handled),
    areas_of_expertise: asArray(form.areas_of_expertise),
    leadership_experience: asText(form.leadership_experience) || null,
    career_level: asText(form.career_level) || null,
    target_industry: asText(form.target_industry) || null,
    desired_state: resolveOther(form.desired_state, form.desired_state_custom) || null,
    desired_district: resolveOther(form.desired_district, form.desired_district_custom) || null,
    desired_city: resolveOther(form.desired_city, form.desired_city_custom) || null,
    mobility_goal: asText(form.mobility_goal) || null,
    skills_to_improve: asArray(form.skills_to_improve),
    preferred_sector: preferredSector,
    other_sector: asText(form.preferred_sector) === OTHER_OPTION ? asText(form.other_sector) || null : null,
    sector_interests: asArray(form.sector_interests),
    career_interests: asArray(form.career_interests),
    custom_sectors: customEntries.custom_sectors,
    custom_careers: customEntries.custom_careers,
    technical_skills: asArray(form.technical_skills),
    soft_skills: asArray(form.soft_skills),
    professional_skills: asArray(form.professional_skills),
    certifications: asArray(form.certifications),
    custom_skills: asArray(form.custom_skills),
    custom_qualifications: asArray(form.custom_qualifications),
    online_courses: asArray(form.online_courses),
    internships: asArray(form.internships),
    projects: asArray(form.projects),
    research_work: asArray(form.research_work),
    volunteering: asArray(form.volunteering),
    achievements: asArray(form.achievements),
    extracurricular_activities: asArray(form.extracurricular_activities),
    interests: asArray(form.interests),
    past_jobs_internships: asArray(form.past_jobs_internships),
    skills_gained: asArray(form.skills_gained),
    fields_of_interest: deriveFieldOfInterest(options, form),
    preferred_work_style: resolveOther(form.preferred_work_style, form.other_work_style, 'Hybrid'),
    work_type_interest: resolveOther(form.work_type_interest, form.other_work_type, 'Technical'),
    higher_education_interest: asText(form.higher_education_interest) || null,
    job_internship_preference: asText(form.job_internship_preference) || null,
    short_term_goal: asText(form.short_term_goal) || null,
    long_term_goal: asText(form.long_term_goal) || null,
    target_career: targetCareer,
    custom_target_career: asText(form.target_career) === OTHER_OPTION ? (typedCustom || null) : null,
    learning_budget: {
      band,
      amount: budgetAmount(band, budget.custom_amount || budget.amount),
      currency: asText(budget.currency) || 'INR',
      period: budgetPeriod(budget.period),
      course_preference: coursePreference(budget.course_preference),
      mode: asText(budget.mode).toLowerCase() || 'online',
      custom_amount: band === 'Custom budget' ? toNumber(budget.custom_amount) : null,
      preferred_duration: asText(budget.preferred_duration) || null,
    },
  };
}

export function validateProfile(form, options, careers) {
  const errors = {};
  const _careerOptions = Array.isArray(careers) && careers.length ? careers : CAREER_PATHS;

  if (!USER_TYPES.includes(form.user_type)) errors.user_type = 'Choose Student or Employee.';

  if (!asText(form.full_name)) errors.full_name = 'Enter your name.';
  else if (form.full_name.length > 120) errors.full_name = 'Keep the full name under 120 characters.';
  if (!asText(form.email)) errors.email = 'Enter your email address.';
  else if (!EMAIL_PATTERN.test(form.email)) errors.email = 'Enter a valid email address.';

  const age = toNumber(form.age);
  if (age === null || age < 16 || age > 100) errors.age = 'Enter an age from 16 to 100.';
  if (!asText(form.state)) errors.state = 'Select your Indian state or union territory.';
  if (form.willing_to_relocate === '') errors.willing_to_relocate = 'Tell us whether you are willing to relocate.';

  if (asText(form.grade_cgpa_percentage)) {
    const grade = toNumber(form.grade_cgpa_percentage);
    if (grade === null || grade < 0 || grade > 100) errors.grade_cgpa_percentage = 'Enter a grade, CGPA, or percentage from 0 to 100.';
  }

  if (form.user_type === 'Student') {
    if (!asText(form.education_level)) errors.education_level = 'Select your education level.';
  } else {
    if (!asText(form.employment_status)) errors.employment_status = 'Select your employment status.';
    if (!asText(form.current_industry)) errors.current_industry = 'Select your current industry.';
    if (!asText(form.job_title)) errors.job_title = 'Enter your current role.';
    if (!asText(form.highest_degree)) errors.highest_degree = 'Enter your highest qualification.';
    const experience = toNumber(form.years_experience);
    if (experience === null || experience < 0 || experience > 60) errors.years_experience = 'Enter experience from 0 to 60 years.';
  }

  if (!asArray(form.sector_interests).length) errors.sector_interests = 'Select at least one interested sector.';
  if (!asText(form.preferred_sector)) errors.preferred_sector = 'Select your primary target sector.';

  if (!asText(form.target_career)) {
    errors.target_career = 'Select a target career.';
  } else if (asText(form.target_career) === OTHER_OPTION) {
    if (!asText(form.custom_target_career)) errors.custom_target_career = 'Enter your custom target career.';
  }

  const customChecks = [
    ['gender', 'gender_custom'],
    ['highest_qualification', 'other_qualification'],
    ['academic_stream', 'other_specialization'],
    ['board', 'board_custom'],
    ['preferred_sector', 'other_sector'],
    ['preferred_work_style', 'other_work_style'],
    ['work_type_interest', 'other_work_type'],
    ['state', 'state_custom'],
    ['district', 'district_custom'],
    ['city', 'city_custom'],
    ['desired_state', 'desired_state_custom'],
    ['desired_district', 'desired_district_custom'],
    ['desired_city', 'desired_city_custom'],
    ['location', 'location_custom'],
    ['desired_location', 'desired_location_custom'],
  ];
  customChecks.forEach(([valueKey, customKey]) => {
    if (asText(form[valueKey]) === OTHER_OPTION && !asText(form[customKey])) {
      errors[customKey] = `Describe the value selected as ${OTHER_OPTION}.`;
    }
  });

  const budget = form.learning_budget && typeof form.learning_budget === 'object' ? form.learning_budget : {};
  const band = asText(budget.band);
  if (!band) errors.budget_band = 'Select how much you want to spend on learning.';
  else if (!BUDGET_BANDS.includes(band)) errors.budget_band = 'Choose a budget option from the list.';
  if (band === 'Custom budget') {
    const customAmount = toNumber(budget.custom_amount);
    if (customAmount === null || customAmount <= 0) errors.budget_custom_amount = 'Enter a custom budget greater than zero.';
  }
  if (budget.amount) {
    const amount = toNumber(budget.amount);
    if (amount === null || amount < 0) errors.budget_amount = 'Enter a non-negative budget amount.';
  }

  return errors;
}

export function reviewItems(form) {
  return REVIEW_FIELDS.map((key) => {
    let value = form[key];
    if (key === 'willing_to_relocate') value = value === '' ? 'Not provided' : value ? 'Yes' : 'No';
    if (key === 'gender') value = resolveOther(value, form.gender_custom);
    if (key === 'location') value = locationText(form);
    if (key === 'desired_location') value = locationText(form, 'desired_');
    if (key === 'highest_qualification') value = resolveOther(value, form.other_qualification);
    if (key === 'academic_stream') value = resolveOther(value, form.other_specialization);
    if (key === 'preferred_sector') value = resolveOther(value, form.other_sector);
    if (key === 'fields_of_interest') value = resolveOther(value, form.other_field_of_interest);
    if (key === 'preferred_work_style') value = resolveOther(value, form.other_work_style);
    if (key === 'work_type_interest') value = resolveOther(value, form.other_work_type);
    if (key === 'target_career' && value === OTHER_OPTION) value = form.custom_target_career || 'Custom career';
    if (key === 'learning_budget' && value && typeof value === 'object') {
      const amount = budgetAmount(asText(value.band), value.custom_amount || value.amount);
      value = [
        asText(value.band),
        Number.isFinite(amount) ? `₹${amount}` : '',
        asText(value.course_preference),
        asText(value.period),
        asText(value.mode),
        asText(value.preferred_duration),
      ].filter(Boolean).join(' • ');
    }
    return {
      label: key.replace(/_/g, ' ').replace(/^./, (character) => character.toUpperCase()),
      value: asText(value),
    };
  }).filter((item) => item.value);
}

export function errorSectionKeys(errors, _userType) {
  const keys = Object.keys(errors);
  const sections = new Set();
  const personalKeys = ['user_type', 'full_name', 'email', 'age', 'gender', 'state', 'district', 'city', 'location', 'willing_to_relocate'];
  const educationKeys = [
    'education_level', 'highest_qualification', 'other_qualification', 'board', 'class_grade',
    'academic_stream', 'other_specialization', 'subjects_of_interest', 'diploma_discipline',
    'specialization', 'iti_trade', 'certification_name', 'institution', 'current_year',
    'graduation_year', 'completion_status', 'grade_scale', 'grade_cgpa_percentage',
    'research_field', 'research_interests', 'employment_status', 'current_industry', 'organization',
    'job_title', 'job_role', 'department', 'years_experience', 'employment_type', 'highest_degree',
    'career_level',
  ];
  const skillKeys = ['technical_skills', 'soft_skills', 'professional_skills', 'certifications', 'custom_skills', 'custom_qualifications', 'online_courses', 'internships', 'projects', 'research_work', 'volunteering', 'achievements', 'extracurricular_activities', 'interests', 'past_jobs_internships', 'skills_gained'];
  const interestKeys = ['sector_interests', 'career_interests', 'preferred_work_style', 'work_type_interest', 'mobility_goal', 'skills_to_improve'];
  const targetKeys = ['preferred_sector', 'other_sector', 'target_career', 'custom_target_career', 'desired_state', 'desired_district', 'desired_city', 'desired_location'];
  const budgetKeys = [
    'budget_band', 'budget_amount', 'budget_custom_amount', 'budget_preferred_duration',
    'budget_period', 'budget_course_preference', 'budget_mode',
  ];

  if (keys.some((key) => personalKeys.includes(key) || (key.endsWith('_custom') && !targetKeys.includes(key)))) sections.add('personal');
  if (keys.some((key) => educationKeys.includes(key))) sections.add('education');
  if (keys.some((key) => skillKeys.includes(key))) sections.add('skills');
  if (keys.some((key) => interestKeys.includes(key))) sections.add('interests');
  if (keys.some((key) => targetKeys.includes(key))) sections.add('target');
  if (keys.some((key) => budgetKeys.includes(key))) sections.add('budget');
  return [...sections];
}
