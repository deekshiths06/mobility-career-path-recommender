import { useCallback, useEffect, useReducer } from 'react';
import { useAuth } from './useAuth';
import { ACTIVITIES_EVENT, ACTIVITIES_STORAGE_KEY } from '../utils/constants';
import { loadActivities, updateActivityStatus, upsertActivity } from '../utils/storage';

export function activityOwnerId(user) {
  return user?.id !== undefined && user?.id !== null ? String(user.id) : 'guest';
}

export default function useLearningActivities() {
  const { user } = useAuth();
  const ownerId = activityOwnerId(user);
  const [, forceRender] = useReducer((value) => value + 1, 0);
  const activities = loadActivities(ownerId);

  useEffect(() => {
    const refresh = (event) => {
      if (!event.detail?.userId || event.detail.userId === ownerId) forceRender();
    };
    const handleStorage = (event) => {
      if (event.key === ACTIVITIES_STORAGE_KEY) forceRender();
    };
    window.addEventListener(ACTIVITIES_EVENT, refresh);
    window.addEventListener('storage', handleStorage);
    return () => {
      window.removeEventListener(ACTIVITIES_EVENT, refresh);
      window.removeEventListener('storage', handleStorage);
    };
  }, [ownerId]);

  const saveActivity = useCallback((activity) => {
    upsertActivity(ownerId, activity);
  }, [ownerId]);

  const updateStatus = useCallback((activityId, status) => {
    updateActivityStatus(ownerId, activityId, status);
  }, [ownerId]);

  return { activities, saveActivity, updateStatus, ownerId };
}
