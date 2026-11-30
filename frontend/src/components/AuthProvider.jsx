import { useCallback, useEffect, useMemo, useState } from 'react';
import { AuthContext } from '../context/authContext';
import { api } from '../services/api';
import {
  PROFILE_STORAGE_KEY,
  UNAUTHORIZED_EVENT,
} from '../utils/constants';
import {
  clearRecommendation,
  clearSession,
  clearStored,
  loadProfile,
  loadSession,
  saveProfile,
  saveSession,
} from '../utils/storage';

function clearLocalData() {
  clearSession();
  clearStored(PROFILE_STORAGE_KEY);
  clearRecommendation();
}

function sameProfileFields(local, server) {
  if (!local || !server) return false;
  return Object.keys(server).every((key) => (
    JSON.stringify(local[key]) === JSON.stringify(server[key])
  ));
}

async function syncProfileFromServer(user) {
  const localProfile = loadProfile();
  try {
    const stored = await api.getMyProfile();
    if (stored?.profile && typeof stored.profile === 'object') {
      const serverProfile = { ...stored.profile, user_type: user.user_type };
      if (!sameProfileFields(localProfile, serverProfile)) {
        clearRecommendation();
      }
      saveProfile(serverProfile);
      return;
    }
  } catch (error) {
    if (error?.status === 401) throw error;
  }
  clearStored(PROFILE_STORAGE_KEY);
  clearRecommendation();
}

export default function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [ready, setReady] = useState(() => !loadSession()?.access_token);

  useEffect(() => {
    const handleUnauthorized = () => {
      setUser(null);
      setReady(true);
    };
    window.addEventListener(UNAUTHORIZED_EVENT, handleUnauthorized);
    return () => window.removeEventListener(UNAUTHORIZED_EVENT, handleUnauthorized);
  }, []);

  useEffect(() => {
    let active = true;
    const session = loadSession();
    if (!session?.access_token) {
      return undefined;
    }

    (async () => {
      try {
        const current = await api.me();
        if (!active) return;
        setUser(current);
        saveSession({ ...session, user: current });
        await syncProfileFromServer(current);
      } catch (error) {
        if (!active) return;
        if (error?.status === 401) {
          clearLocalData();
          setUser(null);
        } else if (session.user) {
          setUser(session.user);
        }
      } finally {
        if (active) setReady(true);
      }
    })();

    return () => { active = false; };
  }, []);

  const register = useCallback(async (payload) => {
    const created = await api.register(payload);
    return created;
  }, []);

  const login = useCallback(async (email, password) => {
    const data = await api.login({ email, password });
    saveSession({
      access_token: data.access_token,
      expires_at: Date.now() + data.expires_in * 1000,
      user: data.user,
    });
    setUser(data.user);
    try {
      await syncProfileFromServer(data.user);
    } catch (error) {
      if (error?.status === 401) {
        clearLocalData();
        setUser(null);
      }
    }
    return data.user;
  }, []);

  const logout = useCallback(async () => {
    await api.logout().catch(() => null);
    clearLocalData();
    setUser(null);
  }, []);

  const value = useMemo(() => ({ user, ready, register, login, logout }), [user, ready, register, login, logout]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
