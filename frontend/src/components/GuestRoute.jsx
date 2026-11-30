import { Navigate, Outlet, useLocation } from 'react-router-dom';
import LoadingState from './LoadingState';
import { useAuth } from '../hooks/useAuth';

export default function GuestRoute() {
  const { user, ready } = useAuth();
  const location = useLocation();

  if (!ready) {
    return (
      <div className="route-loading">
        <LoadingState label="Preparing your workspace..." />
      </div>
    );
  }

  if (user) {
    return <Navigate to="/dashboard" replace state={{ fromPublic: location.pathname }} />;
  }

  return <Outlet />;
}
