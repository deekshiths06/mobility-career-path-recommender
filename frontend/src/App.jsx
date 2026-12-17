import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import AppLayout from './components/AppLayout';
import AuthProvider from './components/AuthProvider';
import ChatWidget from './components/ChatWidget';
import ErrorBoundary from './components/ErrorBoundary';
import GuestRoute from './components/GuestRoute';
import Layout from './components/Layout';
import ProtectedRoute from './components/ProtectedRoute';
import CareersPage from './pages/CareersPage';
import DashboardPage from './pages/DashboardPage';
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import ProfileFormPage from './pages/ProfileFormPage';
import ProgressPage from './pages/ProgressPage';
import RegisterPage from './pages/RegisterPage';
import SettingsPage from './pages/SettingsPage';
import UserSelectPage from './pages/UserSelectPage';

function RoleStartPage({ userType }) {
  return <UserSelectPage initialUserType={userType} />;
}

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <ErrorBoundary>
          <Routes>
            <Route element={<GuestRoute />}>
              <Route element={<Layout />}>
                <Route path="/" element={<HomePage />} />
                <Route path="/login" element={<LoginPage />} />
                <Route path="/register" element={<RegisterPage />} />
                <Route path="/careers" element={<CareersPage />} />
                <Route path="/quick-profile" element={<ProfileFormPage guest />} />
                <Route path="/results" element={<DashboardPage />} />
              </Route>
            </Route>

            <Route element={<ProtectedRoute />}>
              <Route element={<AppLayout />}>
                <Route path="/dashboard" element={<DashboardPage />} />
                <Route path="/profile" element={<ProfileFormPage />} />
                <Route path="/select-user" element={<UserSelectPage />} />
                <Route path="/student" element={<RoleStartPage userType="Student" />} />
                <Route path="/employee" element={<RoleStartPage userType="Employee" />} />
                <Route path="/progress" element={<ProgressPage />} />
                <Route path="/settings" element={<SettingsPage />} />
              </Route>
            </Route>

            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </ErrorBoundary>
        <ErrorBoundary>
          <ChatWidget />
        </ErrorBoundary>
      </AuthProvider>
    </BrowserRouter>
  );
}
