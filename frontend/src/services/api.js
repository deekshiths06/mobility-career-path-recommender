import { PROFILE_STORAGE_KEY, UNAUTHORIZED_EVENT } from '../utils/constants';
import { clearRecommendation, clearSession, clearStored, loadSession } from '../utils/storage';

const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/v1').replace(/\/$/, '');

function validationMessage(data) {
  const errors = Array.isArray(data?.errors) ? data.errors : [];
  const details = errors.map((error) => {
    const location = Array.isArray(error?.loc)
      ? error.loc.filter((part) => !['body', 'query', 'path', 'header', 'cookie'].includes(part)).join('.')
      : '';
    return [location, error?.msg].filter(Boolean).join(': ');
  }).filter(Boolean);
  return details.slice(0, 5).join('; ');
}

async function request(path, options = {}) {
  const session = loadSession();
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...(session?.access_token ? { Authorization: `Bearer ${session.access_token}` } : {}),
      ...(options.headers || {}),
    },
  });

  const contentType = response.headers.get('content-type') || '';
  const data = contentType.includes('application/json') ? await response.json() : await response.text();

  if (!response.ok) {
    if (
      response.status === 401
      && !path.startsWith('/auth/login')
      && !path.startsWith('/auth/register')
    ) {
      clearSession();
      clearStored(PROFILE_STORAGE_KEY);
      clearRecommendation();
      window.dispatchEvent(new CustomEvent(UNAUTHORIZED_EVENT));
    }

    const detail = typeof data === 'object' && data
      ? validationMessage(data) || data.detail || data.error || 'Request failed'
      : 'Request failed';
    const error = new Error(typeof detail === 'string' ? detail : 'Request failed');
    error.status = response.status;
    error.data = data;
    throw error;
  }

  return data;
}

export const api = {
  register: (payload) => request('/auth/register', { method: 'POST', body: JSON.stringify(payload) }),
  login: (payload) => request('/auth/login', { method: 'POST', body: JSON.stringify(payload) }),
  me: () => request('/auth/me'),
  logout: () => request('/auth/logout', { method: 'POST' }),
  getMyProfile: () => request('/me/profile'),
  saveMyProfile: (profile) => request('/me/profile', { method: 'POST', body: JSON.stringify({ profile }) }),
  clearMyProfile: () => request('/me/profile', { method: 'DELETE' }),
  saveMyRecommendations: () => request('/me/recommendations', { method: 'POST' }),
  getProfileOptions: () => request('/profile-options'),
  getLocations: (level, parent) => {
    const params = new URLSearchParams({ level });
    if (parent) params.set('parent', parent);
    return request(`/locations?${params.toString()}`);
  },
  getHealth: () => request('/health'),
  getMetadata: () => request('/metadata'),
  getCareers: () => request('/careers'),
  getCareer: (career) => request(`/careers/${encodeURIComponent(career)}`),
  checkEligibility: (profile) => request('/eligibility', { method: 'POST', body: JSON.stringify(profile) }),
  getSkillGap: (profile) => request('/skill-gap', { method: 'POST', body: JSON.stringify(profile) }),
  getPathway: (profile) => request('/pathway', { method: 'POST', body: JSON.stringify(profile) }),
  getTrainingPlan: (profile) => request('/training-plan', { method: 'POST', body: JSON.stringify(profile) }),
  getLearningRecommendations: (profile) => request('/learning-recommendations', { method: 'POST', body: JSON.stringify(profile) }),
  recommend: (profile) => request('/recommend', { method: 'POST', body: JSON.stringify(profile) }),
};

export { API_BASE_URL };
