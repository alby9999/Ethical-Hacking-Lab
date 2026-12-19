import React from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { ShieldAlert } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import LoadingSpinner from './LoadingSpinner';

export function ProtectedRoute({ children }) {
  const { user, loading } = useAuth();
  const location = useLocation();

  if (loading) return <LoadingSpinner />;
  if (!user) return <Navigate to="/auth" state={{ from: location.pathname }} replace />;
  return children;
}

export function AdminRoute({ children }) {
  const { user, loading } = useAuth();
  const location = useLocation();

  if (loading) return <LoadingSpinner />;
  if (!user) return <Navigate to="/auth" state={{ from: location.pathname }} replace />;
  if (user.role !== 'admin') {
    return (
      <div className="max-w-lg mx-auto my-16 glass-card rounded-2xl p-8 text-center border-rose-500/30">
        <div className="h-14 w-14 rounded-2xl bg-rose-500/15 border border-rose-500/30 flex items-center justify-center mx-auto mb-4">
          <ShieldAlert className="h-7 w-7 text-rose-400" />
        </div>
        <h2 className="text-xl font-bold text-white mb-2">Administrator Access Required</h2>
        <p className="text-sm text-slate-400">
          Your current role (<span className="text-cyan-300 font-mono">{user.role}</span>) does not have permission to access the Admin Dashboard. Role-based authorization is enforced on both client and server.
        </p>
      </div>
    );
  }
  return children;
}
