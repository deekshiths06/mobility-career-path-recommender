from pathlib import Path
p=Path('frontend/src/components/AuthProvider.jsx')
s=p.read_text(encoding='utf-8')
old = """import { useCallback, useEffect, useMemo, useState } from 'react';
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
} from '../utils/storage';"""
# already same
assert "import { useCallback, useEffect, useMemo, useState } from 'react';" in s
old2 = """  const value = useMemo(() => ({ user, ready, register, login, logout }), [user, ready, register, login, logout]);"""
new2 = """  const refreshUser = useCallback(async () => {
    const current = await api.me();
    setUser(current);
    const session = loadSession();
    if (session?.access_token) saveSession({ ...session, user: current });
    return current;
  }, []);

  const updateUserType = useCallback(async (userType) => {
    const updated = await api.updateMyUserType(userType);
    setUser(updated);
    const session = loadSession();
    if (session?.access_token) saveSession({ ...session, user: updated });
    const localProfile = loadProfile();
    if (localProfile && typeof localProfile === 'object') {
      saveProfile({
        ...localProfile,
        user_type: updated.user_type,
        current_academic_level: updated.user_type === 'Employee'
          ? (localProfile.current_academic_level === 'Student' || !localProfile.current_academic_level ? 'Working Professional' : localProfile.current_academic_level)
          : (localProfile.current_academic_level === 'Working Professional' ? 'Student' : localProfile.current_academic_level),
      });
    }
    clearRecommendation();
    return updated;
  }, []);

  const value = useMemo(() => ({ user, ready, register, login, logout, refreshUser, updateUserType }), [user, ready, register, login, logout, refreshUser, updateUserType]);"""
assert old2 in s
p.write_text(s.replace(old2,new2), encoding='utf-8')
print('ok')
