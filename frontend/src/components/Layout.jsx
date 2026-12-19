import React, { useState } from 'react';
import { NavLink, Link, useNavigate } from 'react-router-dom';
import {
  LayoutDashboard,
  KeyRound,
  MailWarning,
  DatabaseZap,
  Network,
  Bug,
  GraduationCap,
  BookOpen,
  UserCircle,
  ShieldCheck,
  LogOut,
  Menu,
  X,
  Lock,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useToast } from './CyberToast';

const NAV_ITEMS = [
  { to: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { label: 'VIRTUAL LABS', isHeader: true },
  { to: '/labs/brute-force', label: 'Brute-Force Sim', icon: KeyRound },
  { to: '/labs/phishing', label: 'Phishing Lab', icon: MailWarning },
  { to: '/labs/sql-injection', label: 'SQL Injection Lab', icon: DatabaseZap },
  { to: '/labs/network-security', label: 'Network Security', icon: Network },
  { to: '/labs/malware-awareness', label: 'Malware & Keylogger', icon: Bug },
  { label: 'LEARN & ASSESS', isHeader: true },
  { to: '/quiz', label: 'Cyber Quiz', icon: GraduationCap },
  { to: '/learning-center', label: 'Learning Center', icon: BookOpen },
  { to: '/profile', label: 'Profile & Badges', icon: UserCircle },
];

export default function Layout({ children }) {
  const { user, logout } = useAuth();
  const { notify } = useToast();
  const navigate = useNavigate();
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const handleLogout = async () => {
    await logout();
    notify('Signed out safely.', 'info');
    navigate('/');
  };

  const renderLinks = (onSelect) => (
    <nav className="flex flex-col gap-1 px-3 py-4 overflow-y-auto flex-1">
      {NAV_ITEMS.map((item, idx) => {
        if (item.isHeader) {
          return (
            <p key={idx} className="px-3 pt-4 pb-1.5 text-[10px] font-bold tracking-[0.16em] text-slate-500">
              {item.label}
            </p>
          );
        }
        const Icon = item.icon;
        return (
          <NavLink
            key={item.to}
            to={item.to}
            onClick={onSelect}
            className={({ isActive }) =>
              `flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-all ${
                isActive
                  ? 'bg-gradient-to-r from-cyan-500/20 via-blue-500/15 to-violet-500/10 text-cyan-200 border border-cyan-500/35 shadow-glow-cyan'
                  : 'text-slate-400 hover:text-slate-100 hover:bg-slate-800/50 border border-transparent'
              }`
            }
          >
            <Icon className="h-4 w-4 shrink-0" />
            <span className="truncate">{item.label}</span>
          </NavLink>
        );
      })}

      {user?.role === 'admin' && (
        <>
          <p className="px-3 pt-4 pb-1.5 text-[10px] font-bold tracking-[0.16em] text-violet-400/80">
            ADMINISTRATION
          </p>
          <NavLink
            to="/admin"
            onClick={onSelect}
            className={({ isActive }) =>
              `flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-all ${
                isActive
                  ? 'bg-violet-500/20 text-violet-200 border border-violet-500/40 shadow-glow-violet'
                  : 'text-violet-300/80 hover:text-violet-100 hover:bg-violet-500/10 border border-transparent'
              }`
            }
          >
            <ShieldCheck className="h-4 w-4 shrink-0" />
            <span>Admin Dashboard</span>
          </NavLink>
        </>
      )}
    </nav>
  );

  return (
    <div className="min-h-screen flex bg-[#040814]">
      {/* Desktop Sidebar */}
      <aside className="hidden lg:flex lg:flex-col w-64 shrink-0 border-r border-slate-800/80 bg-[#060d1f]/90 backdrop-blur-xl sticky top-0 h-screen">
        <Link to="/dashboard" className="flex items-center gap-2.5 px-5 py-4 border-b border-slate-800/70">
          <img
            src="/logo-mark.png"
            alt="ETHICALHACK LAB logo"
            width={40}
            height={40}
            decoding="async"
            className="h-10 w-10 object-contain shrink-0 drop-shadow-[0_0_12px_rgba(16,185,129,0.35)]"
          />
          <div>
            <p className="text-sm font-extrabold tracking-wide text-white leading-none">
              ETHICALHACK <span className="text-emerald-400">LAB</span>
            </p>
            <p className="text-[10px] text-slate-400 tracking-wider uppercase mt-0.5">Cyber Awareness</p>
          </div>
        </Link>

        {renderLinks()}

        {/* Safety indicator + Logout */}
        <div className="p-3.5 border-t border-slate-800/70 space-y-2.5">
          <div className="rounded-xl bg-emerald-500/10 border border-emerald-500/25 px-3 py-2 flex items-center gap-2">
            <Lock className="h-3.5 w-3.5 text-emerald-400 shrink-0" />
            <span className="text-[11px] text-emerald-200 leading-tight">Isolated Training Sandbox</span>
          </div>
          <button
            onClick={handleLogout}
            className="w-full flex items-center justify-center gap-2 px-3 py-2 rounded-xl text-xs font-semibold text-slate-300 hover:text-rose-300 hover:bg-rose-500/10 border border-slate-800 hover:border-rose-500/30 transition"
          >
            <LogOut className="h-3.5 w-3.5" />
            Sign Out
          </button>
        </div>
      </aside>

      {/* Mobile Drawer */}
      {sidebarOpen && (
        <div className="fixed inset-0 z-50 lg:hidden flex">
          <div className="fixed inset-0 bg-black/70 backdrop-blur-sm" onClick={() => setSidebarOpen(false)} />
          <aside className="relative z-10 flex flex-col w-72 max-w-[82vw] bg-[#060d1f] border-r border-slate-800 h-full">
            <div className="flex items-center justify-between px-5 py-4 border-b border-slate-800">
              <div className="flex items-center gap-2.5">
                <img src="/logo-mark.png" alt="ETHICALHACK LAB logo" width={32} height={32} decoding="async" className="h-8 w-8 object-contain shrink-0" />
                <span className="text-sm font-extrabold text-white">ETHICALHACK <span className="text-emerald-400">LAB</span></span>
              </div>
              <button onClick={() => setSidebarOpen(false)} className="p-1.5 rounded-lg text-slate-400 hover:text-white">
                <X className="h-5 w-5" />
              </button>
            </div>
            {renderLinks(() => setSidebarOpen(false))}
            <div className="p-4 border-t border-slate-800">
              <button onClick={handleLogout} className="w-full btn-danger justify-center py-2.5 text-sm">
                <LogOut className="h-4 w-4" />
                Sign Out
              </button>
            </div>
          </aside>
        </div>
      )}

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col min-w-0">
        <header className="sticky top-0 z-30 h-16 px-4 sm:px-6 lg:px-8 border-b border-slate-800/70 bg-[#050a18]/80 backdrop-blur-xl flex items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <button
              onClick={() => setSidebarOpen(true)}
              aria-label="Open menu"
              className="lg:hidden p-2 rounded-xl border border-slate-700/70 bg-slate-900/70 text-slate-200 hover:border-cyan-500/50"
            >
              <Menu className="h-5 w-5" />
            </button>
            <div className="hidden sm:flex items-center gap-2 text-xs text-slate-400">
              <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" />
              <span>Safe Educational Mode Active • All Simulations Local & Fictional</span>
            </div>
          </div>

          {user && (
            <Link
              to="/profile"
              className="flex items-center gap-3 px-2.5 py-1.5 rounded-xl hover:bg-slate-800/50 transition"
            >
              <div className="text-right hidden sm:block">
                <p className="text-sm font-semibold text-white leading-tight">{user.full_name}</p>
                <p className="text-[11px] text-cyan-300 capitalize">{user.role === 'admin' ? 'Administrator' : `${user.experience_level} learner`}</p>
              </div>
              <div
                className="h-9 w-9 rounded-xl flex items-center justify-center text-white font-bold text-sm border border-white/15 shrink-0"
                style={{ backgroundColor: user.avatar_color || '#06b6d4' }}
              >
                {(user.full_name || 'U').slice(0, 1).toUpperCase()}
              </div>
            </Link>
          )}
        </header>

        <main className="flex-1 p-4 sm:p-6 lg:p-8 max-w-[1440px] w-full mx-auto animate-fade-up">
          {children}
        </main>
      </div>
    </div>
  );
}
