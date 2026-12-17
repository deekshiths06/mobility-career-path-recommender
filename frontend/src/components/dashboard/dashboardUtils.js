import { asText } from '../../utils/profileSchema';

export const EVIDENCE_LABELS = {
  field_of_interest: 'Field of interest',
  preferred_work_style: 'Preferred work style',
  work_type_interest: 'Work type interest',
  highest_qualification: 'Highest qualification',
  stream: 'Stream / specialization',
  location: 'Location',
  age: 'Age',
  grade_cgpa_percentage: 'Grade / CGPA / percentage',
  relocation: 'Relocation',
  preferred_sector: 'Preferred sector',
  academic_stream: 'Academic stream',
};

export const PROFILE_FIELDS = [
  'full_name', 'email', 'age', 'gender', 'country', 'state', 'district', 'city', 'location',
  'preferred_location', 'willing_to_relocate', 'languages_known', 'education_level',
  'highest_qualification', 'other_qualification', 'board', 'class_grade', 'academic_stream',
  'subjects_of_interest', 'diploma_discipline', 'specialization', 'iti_trade',
  'certification_name', 'institution', 'current_year', 'graduation_year', 'completion_status',
  'grade_scale', 'grade_cgpa_percentage', 'research_field', 'research_interests', 'stream',
  'current_academic_level', 'employment_status', 'current_industry', 'organization', 'job_title',
  'job_role', 'department', 'years_experience', 'employment_type', 'employment_location',
  'highest_degree', 'management_skills', 'training_completed', 'projects_handled',
  'areas_of_expertise', 'leadership_experience', 'career_level', 'target_industry',
  'desired_location', 'mobility_goal', 'skills_to_improve', 'preferred_sector', 'other_sector',
  'sector_interests', 'career_interests', 'technical_skills', 'soft_skills', 'certifications',
  'custom_skills', 'custom_qualifications', 'online_courses', 'internships', 'projects',
  'research_work', 'volunteering', 'achievements', 'extracurricular_activities', 'interests',
  'past_jobs_internships', 'skills_gained', 'fields_of_interest', 'preferred_work_style',
  'work_type_interest', 'higher_education_interest', 'job_internship_preference',
  'short_term_goal', 'long_term_goal', 'target_career', 'custom_target_career', 'learning_budget',
];

export const SECTION_COPY = {
  recommendations: {
    title: 'Career recommendations',
    description: 'How well your profile fits the career you want to explore.',
    icon: 'sparkles',
  },
  pathway: {
    title: 'Career pathway',
    description: 'A clear route from where you are now to your target career.',
    icon: 'route',
  },
  'skill-gap': {
    title: 'Skill gap analysis',
    description: 'Skills already matched and skills to develop for your target role.',
    icon: 'puzzle',
  },
  learning: {
    title: 'Learning resources',
    description: 'Courses and certification areas that can help you prepare.',
    icon: 'book-open',
  },
  training: {
    title: 'Training planner',
    description: 'Plan what to learn next and keep track of your progress.',
    icon: 'wallet',
  },
};

export function asObject(value) {
  return value && typeof value === 'object' && !Array.isArray(value) ? value : {};
}

export function asArray(value) {
  return Array.isArray(value) ? value : [];
}

export function hasText(value) {
  return typeof value === 'string' && value.trim().length > 0;
}

export function presentValue(value) {
  if (hasText(value)) return value;
  if (typeof value === 'number' && Number.isFinite(value)) return String(value);
  return null;
}

export function textOr(value, fallback = '') {
  return presentValue(value) || fallback;
}

export function listText(value) {
  if (!Array.isArray(value)) return null;
  const items = value.filter(hasText);
  return items.length ? items.join(', ') : null;
}

export function displayList(value) {
  if (hasText(value)) return value;
  return listText(value);
}

export function labelOf(value) {
  if (hasText(value)) return value;
  const item = asObject(value);
  return textOr(item.skill, textOr(item.title, textOr(item.label, textOr(item.name, null))));
}

export function finiteNumber(value) {
  const number = Number(value);
  return Number.isFinite(number) ? number : null;
}

export function formatShare(value) {
  const number = finiteNumber(value);
  return number === null ? 'Not provided' : `${(number * 100).toFixed(1)}%`;
}

export function formatAmount(amount, currency) {
  const number = finiteNumber(amount);
  if (number === null) return null;
  return `${number.toLocaleString()}${hasText(currency) ? ` ${currency}` : ''}`;
}

export function formatCost(item) {
  return formatAmount(item?.cost_amount, item?.cost_currency) || 'Price unavailable';
}

export function coveragePercent(value) {
  const number = finiteNumber(value);
  return number === null ? 'Not available' : `${Math.round(number * 100)}%`;
}

export function coverageWidth(value) {
  const number = finiteNumber(value);
  if (number === null) return 0;
  return Math.min(100, Math.max(0, number * 100));
}

export function humanize(key) {
  return String(key).replace(/_/g, ' ').replace(/^./, (character) => character.toUpperCase());
}

export function friendlyLabel(key) {
  return EVIDENCE_LABELS[key] || humanize(String(key).replace(/_not_observed$/, ''));
}

export function requirementText(item) {
  if (hasText(item)) return item;
  return textOr(item?.label, textOr(item?.message, textOr(item?.code, 'Requirement reported')));
}

export function safeUrl(value) {
  const url = asText(value);
  if (!/^https?:\/\//i.test(url)) return null;
  return url;
}

export function summaryValue(key, value) {
  if (Array.isArray(value)) return value.filter(hasText).join(', ') || null;
  if (value && typeof value === 'object') {
    return Object.entries(value)
      .map(([name, item]) => `${humanize(name)}: ${asText(item) || presentValue(item) || 'Not provided'}`)
      .join(' · ') || null;
  }
  if (/amount|cost|total|max/i.test(key)) {
    return formatAmount(value, null) || presentValue(value);
  }
  if (typeof value === 'boolean') return value ? 'Yes' : 'No';
  return presentValue(value);
}

export function evidenceItems(evidence) {
  return Object.entries(asObject(evidence)).map(([key, rawValue]) => {
    const value = asObject(rawValue);
    const label = friendlyLabel(key);
    const minimum = finiteNumber(value.observed_min);
    const maximum = finiteNumber(value.observed_max);
    const range = minimum !== null && maximum !== null ? `${minimum}–${maximum}` : null;

    if (key === 'field_of_interest') {
      return {
        key,
        label,
        satisfied: value.matches === true,
        detail: `Your interest: ${textOr(value.user_value)}; observed: ${textOr(value.observed_value)}`,
      };
    }

    if (key === 'relocation') {
      return {
        key,
        label,
        satisfied: value.willing_to_relocate === true || value.current_location_observed === true,
        detail: `Willing to relocate: ${value.willing_to_relocate === true ? 'Yes' : 'No'}; current location observed: ${value.current_location_observed === true ? 'Yes' : 'No'}`,
      };
    }

    const satisfied = value.observed === true;
    let detail = null;
    if (range) {
      detail = `Observed range: ${range}; your value: ${textOr(value.user_value)}`;
    } else if (satisfied) {
      detail = presentValue(value.user_value) ? `Matched value: ${value.user_value}` : null;
    } else if (presentValue(value.observed_value)) {
      detail = `Your value: ${textOr(value.user_value)}; observed: ${value.observed_value}`;
    } else if (finiteNumber(value.observed_count) !== null) {
      detail = `Observed in ${value.observed_count} records (${formatShare(value.observed_share)})`;
    }

    return { key, label, satisfied, detail };
  });
}

export function reliableBudget(budget) {
  const value = asObject(budget);
  return (
    value.complete === true
    && asArray(value.unpriced_skills).length === 0
    && finiteNumber(value.total_amount) !== null
  );
}

export function isFilled(value) {
  if (Array.isArray(value)) return value.some(hasText);
  if (typeof value === 'boolean') return true;
  return presentValue(value) !== null;
}

export function profileCompletion(profile) {
  const filled = PROFILE_FIELDS.filter((field) => isFilled(profile[field])).length;
  return { filled, total: PROFILE_FIELDS.length };
}

export function sectionFromHash(hash) {
  const map = {
    '#recommendations': 'recommendations',
    '#explanation': 'recommendations',
    '#pathway': 'pathway',
    '#skill-gap': 'skill-gap',
    '#learning': 'learning',
    '#training': 'training',
    '#budget-summary': 'training',
    '#data-sources': 'recommendations',
  };
  return map[hash] || null;
}

export function firstName(fullName) {
  return String(fullName || '').trim().split(/\s+/)[0] || 'there';
}

export function coursePrice(course) {
  const value = asObject(course);
  if (value.fee_verified === true) {
    if (value.is_free === true || finiteNumber(value.fee_amount) === 0) return 'Free';
    return formatAmount(value.fee_amount, value.fee_currency) || textOr(value.price, 'Price unavailable');
  }
  return textOr(value.price, 'Price unavailable');
}

export function courseDuration(course) {
  const value = asObject(course);
  if (value.duration_verified === true && hasText(value.duration)) return value.duration;
  return 'Not verified';
}

export function credentialTypeLabel(value) {
  const map = {
    professional_certification: 'Professional certification',
    course_completion: 'Course completion',
    practical_credential: 'Practical credential',
    free_learning: 'Free learning',
  };
  return map[value] || humanize(String(value || 'Credential'));
}

export function credentialPrice(credential) {
  const value = asObject(credential);
  if (value.fee_verified === true) {
    if (value.is_free === true || finiteNumber(value.fee_amount) === 0) return 'Free';
    return formatAmount(value.fee_amount, value.fee_currency) || textOr(value.price_note, 'Price unavailable');
  }
  return textOr(value.price_note, 'Check official provider pricing');
}

export function credentialDuration(credential) {
  const value = asObject(credential);
  if (value.duration_verified === true && hasText(value.duration)) return value.duration;
  return null;
}

export function examRequiredText(value) {
  if (value === true) return 'Yes';
  if (value === false) return 'No';
  return null;
}

export function budgetPeriod(period) {
  if (period === 'one_time') return 'one-time budget';
  if (period === 'monthly') return 'monthly budget';
  if (period === 'yearly') return 'yearly budget';
  return textOr(period, null);
}

export function requirementRows(items) {
  return asArray(items).map((item) => {
    const value = asObject(item);
    return {
      label: friendlyLabel(value.label || value.code || value.requirement || item),
      detail: hasText(value.message)
        ? value.message
        : [presentValue(value.user_value), presentValue(value.dataset_value)].filter(Boolean).join(' → ') || null,
      satisfied: value.satisfied === true,
    };
  });
}
