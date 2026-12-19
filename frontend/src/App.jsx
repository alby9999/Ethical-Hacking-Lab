import React, { Suspense, lazy } from 'react';
import { Navigate, Route, Routes } from 'react-router-dom';
import Layout from './components/Layout';
import LoadingSpinner from './components/LoadingSpinner';
import { AdminRoute, ProtectedRoute } from './components/ProtectedRoute';

// Route-level code splitting for faster initial page load
const LandingPage = lazy(() => import('./pages/LandingPage'));
const AuthPage = lazy(() => import('./pages/AuthPage'));
const DashboardPage = lazy(() => import('./pages/DashboardPage'));
const BruteForceLabPage = lazy(() => import('./pages/BruteForceLabPage'));
const PhishingLabPage = lazy(() => import('./pages/PhishingLabPage'));
const SqlInjectionLabPage = lazy(() => import('./pages/SqlInjectionLabPage'));
const NetworkSecurityLabPage = lazy(() => import('./pages/NetworkSecurityLabPage'));
const MalwareAwarenessPage = lazy(() => import('./pages/MalwareAwarenessPage'));
const QuizPage = lazy(() => import('./pages/QuizPage'));
const LearningCenterPage = lazy(() => import('./pages/LearningCenterPage'));
const ProfilePage = lazy(() => import('./pages/ProfilePage'));
const AdminDashboardPage = lazy(() => import('./pages/AdminDashboardPage'));

function WithLayout({ children }) {
  return (
    <ProtectedRoute>
      <Layout>{children}</Layout>
    </ProtectedRoute>
  );
}

export default function App() {
  return (
    <Suspense fallback={<LoadingSpinner label="Loading module..." />}>
      <Routes>
        {/* Public pages */}
        <Route path="/" element={<LandingPage />} />
        <Route path="/auth" element={<AuthPage />} />

        {/* Authenticated learner workspace */}
        <Route path="/dashboard" element={<WithLayout><DashboardPage /></WithLayout>} />
        <Route path="/labs/brute-force" element={<WithLayout><BruteForceLabPage /></WithLayout>} />
        <Route path="/labs/phishing" element={<WithLayout><PhishingLabPage /></WithLayout>} />
        <Route path="/labs/sql-injection" element={<WithLayout><SqlInjectionLabPage /></WithLayout>} />
        <Route path="/labs/network-security" element={<WithLayout><NetworkSecurityLabPage /></WithLayout>} />
        <Route path="/labs/malware-awareness" element={<WithLayout><MalwareAwarenessPage /></WithLayout>} />
        <Route path="/quiz" element={<WithLayout><QuizPage /></WithLayout>} />
        <Route path="/learning-center" element={<WithLayout><LearningCenterPage /></WithLayout>} />
        <Route path="/profile" element={<WithLayout><ProfilePage /></WithLayout>} />

        {/* Strictly RBAC-protected admin dashboard */}
        <Route
          path="/admin"
          element={
            <AdminRoute>
              <Layout><AdminDashboardPage /></Layout>
            </AdminRoute>
          }
        />

        {/* Fallback */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Suspense>
  );
}
