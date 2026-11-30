import {
  ACTIVITIES_EVENT,
  ACTIVITIES_STORAGE_KEY,
  AUTH_STORAGE_KEY,
  PROFILE_STORAGE_KEY,
  RECOMMENDATION_DATE_KEY,
  RECOMMENDATION_PROFILE_KEY,
  RECOMMENDATION_STORAGE_KEY,
} from './constants';

export function loadStored(key, fallback = null) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

export function saveStored(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}

export function clearStored(key) {
  localStorage.removeItem(key);
}

export function loadProfile() {
  return loadStored(PROFILE_STORAGE_KEY, null);
}

export function saveProfile(profile) {
  saveStored(PROFILE_STORAGE_KEY, profile);
}

function stableValue(value) {
  if (Array.isArray(value)) return value.map(stableValue);
  if (value && typeof value === 'object') {
    return Object.keys(value)
      .sort()
      .reduce((result, key) => ({ ...result, [key]: stableValue(value[key]) }), {});
  }
  return value;
}

export function profileSignature(profile) {
  if (!profile || typeof profile !== 'object') return null;
  return JSON.stringify(stableValue(profile));
}

export function loadRecommendation() {
  return loadStored(RECOMMENDATION_STORAGE_KEY, null);
}

export function loadRecommendationDate() {
  return loadStored(RECOMMENDATION_DATE_KEY, null);
}

export function recommendationMatchesProfile(profile) {
  const signature = loadStored(RECOMMENDATION_PROFILE_KEY, null);
  return Boolean(signature && signature === profileSignature(profile));
}

export function saveRecommendation(result, profile = null) {
  saveStored(RECOMMENDATION_STORAGE_KEY, result);
  saveStored(RECOMMENDATION_DATE_KEY, new Date().toISOString());
  if (profile) saveStored(RECOMMENDATION_PROFILE_KEY, profileSignature(profile));
}

export function clearRecommendation() {
  clearStored(RECOMMENDATION_STORAGE_KEY);
  clearStored(RECOMMENDATION_PROFILE_KEY);
  clearStored(RECOMMENDATION_DATE_KEY);
}

export function loadSession() {
  return loadStored(AUTH_STORAGE_KEY, null);
}

export function saveSession(session) {
  saveStored(AUTH_STORAGE_KEY, session);
}

export function clearSession() {
  clearStored(AUTH_STORAGE_KEY);
}

function allActivities() {
  const stored = loadStored(ACTIVITIES_STORAGE_KEY, {});
  return stored && typeof stored === 'object' && !Array.isArray(stored) ? stored : {};
}

export function loadActivities(userId = 'guest') {
  const activities = allActivities()[String(userId)];
  return Array.isArray(activities) ? activities : [];
}

export function saveActivities(userId, activities) {
  const stored = allActivities();
  stored[String(userId)] = Array.isArray(activities) ? activities : [];
  saveStored(ACTIVITIES_STORAGE_KEY, stored);
  if (typeof window !== 'undefined') {
    window.dispatchEvent(new CustomEvent(ACTIVITIES_EVENT, { detail: { userId: String(userId) } }));
  }
}

export function clearActivities(userId = 'guest') {
  const stored = allActivities();
  delete stored[String(userId)];
  saveStored(ACTIVITIES_STORAGE_KEY, stored);
  if (typeof window !== 'undefined') {
    window.dispatchEvent(new CustomEvent(ACTIVITIES_EVENT, { detail: { userId: String(userId) } }));
  }
}

export function upsertActivity(userId, activity) {
  if (!activity || !activity.id) return loadActivities(userId);
  const activities = loadActivities(userId);
  const index = activities.findIndex((item) => item?.id === activity.id);
  const next = [...activities];
  if (index >= 0) {
    next[index] = { ...next[index], ...activity, updated_at: new Date().toISOString() };
  } else {
    next.push({ ...activity, created_at: new Date().toISOString(), updated_at: new Date().toISOString() });
  }
  saveActivities(userId, next);
  return next;
}

export function updateActivityStatus(userId, activityId, status) {
  const activities = loadActivities(userId);
  const next = activities.map((item) => (
    item?.id === activityId
      ? { ...item, status, updated_at: new Date().toISOString() }
      : item
  ));
  saveActivities(userId, next);
  return next;
}
