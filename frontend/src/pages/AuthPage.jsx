import React, { useState } from 'react';
import { Link, useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import { ArrowLeft, Lock, Mail, User, Sparkles, AlertCircle, CheckCircle2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../components/CyberToast';

export default function AuthPage() {
  const [searchParams] = useSearchParams();
  const initialMode = searchParams.get('mode') === 'register' ? 'register' : 'login';
  const [mode, setMode] = useState(initialMode);

  const [form, setForm] = useState({
    full_name: '',
    username: '',
    email: '',
    password: '',
    experience_level: 'beginner',
  });
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const { login, register } = useAuth();
  const { notify } = useToast();
  const navigate = useNavigate();
  const location = useLocation();
  const redirectTo = location.state?.from || '/dashboard';

  const handleChange = (e) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }));
    setError('');
  };

  const validateClient = () => {
    if (!form.email.trim() || !form.password) return 'Email and password are required.';
    if (mode === 'register') {
      if (form.full_name.trim().length < 2) return 'Please enter your full name (at least 2 characters).';
      if (!/^[A-Za-z0-9_.-]{3,32}$/.test(form.username.trim())) {
        return 'Username must be 3–32 characters using letters, numbers, _, ., or -.';
      }
      if (form.password.length < 8) return 'Password must be at least 8 characters long.';
      if (!/[A-Z]/.test(form.password) || !/[a-z]/.test(form.password) || !/\d/.test(form.password)) {
        return 'Password must include uppercase, lowercase, and at least one number.';
      }
    }
    return '';
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationErr = validateClient();
    if (validationErr) {
      setError(validationErr);
      return;
    }

    setSubmitting(true);
    setError('');
    try {
      if (mode === 'login') {
        const user = await login(form.email.trim(), form.password);
        notify(`Welcome back, ${user.full_name}!`, 'success');
        navigate(user.role === 'admin' && redirectTo === '/dashboard' ? '/dashboard' : redirectTo, { replace: true });
      } else {
        const user = await register({
          full_name: form.full_name.trim(),
          username: form.username.trim(),
          email: form.email.trim(),
          password: form.password,
          experience_level: form.experience_level,
        });
        notify(`Account created! Welcome to EthicalHack Lab, ${user.full_name}.`, 'success');
        navigate('/dashboard', { replace: true });
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  const fillDemo = (role) => {
    setMode('login');
    setError('');
    if (role === 'admin') {
      setForm((prev) => ({ ...prev, email: 'admin@ethicalhack.lab', password: 'AdminShield!2026' }));
    } else {
      setForm((prev) => ({ ...prev, email: 'alex@ethicalhack.lab', password: 'CyberLearn!2026' }));
    }
  };

  return (
    <div className="min-h-screen bg-[#040814] cyber-grid flex items-center justify-center p-4 sm:p-6">
      <div className="w-full max-w-4xl grid lg:grid-cols-12 gap-6 items-stretch">
        {/* Left Brand & Demo Credentials Card */}
        <div className="lg:col-span-5 glass-card rounded-3xl p-7 flex flex-col justify-between border-cyan-500/25">
          <div>
            <Link to="/" className="inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-cyan-300 mb-6 transition">
              <ArrowLeft className="h-3.5 w-3.5" /> Back to Home
            </Link>
            <div className="mb-5">
              <img
                src="/logo-transparent.png"
                alt="ETHICALHACK LAB"
                width={143}
                height={96}
                decoding="async"
                className="h-24 w-auto object-contain drop-shadow-[0_0_18px_rgba(16,185,129,0.28)]"
              />
            </div>
            <h1 className="text-2xl font-bold text-white mb-2">
              {mode === 'login' ? 'Sign In to Your Sandbox' : 'Create Your Learner Profile'}
            </h1>
            <p className="text-sm text-slate-400 leading-relaxed">
              Your progress, quiz scores, and badges are stored safely in SQLite with salted <span className="text-cyan-300 font-mono">scrypt</span> password hashing — never plaintext.
            </p>

            <div className="mt-6 space-y-2.5 text-xs text-slate-300">
              <div className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> Track all 5 interactive virtual labs</div>
              <div className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> Unlock 10 cybersecurity achievement badges</div>
              <div className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> HttpOnly SameSite session protection</div>
            </div>
          </div>

          <div className="mt-8 rounded-2xl bg-slate-950/75 border border-cyan-500/20 p-4 space-y-3">
            <p className="text-[11px] font-bold uppercase tracking-wider text-cyan-300 flex items-center gap-1.5">
              <Sparkles className="h-3.5 w-3.5" /> Quick Demo Accounts (Fictional)
            </p>
            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                onClick={() => fillDemo('student')}
                className="rounded-xl border border-cyan-500/30 bg-cyan-500/10 px-3 py-2 text-xs font-semibold text-cyan-200 hover:bg-cyan-500/20 transition"
              >
                Fill Student
              </button>
              <button
                type="button"
                onClick={() => fillDemo('admin')}
                className="rounded-xl border border-violet-500/30 bg-violet-500/10 px-3 py-2 text-xs font-semibold text-violet-200 hover:bg-violet-500/20 transition"
              >
                Fill Admin
              </button>
            </div>
            <p className="text-[10px] text-slate-500 leading-relaxed">
              Use fictional accounts only — never enter real personal passwords into training platforms.
            </p>
          </div>
        </div>

        {/* Right Form Card */}
        <div className="lg:col-span-7 glass-card rounded-3xl p-7 sm:p-9 border-slate-700/70">
          <div className="flex rounded-xl bg-slate-950/80 p-1 border border-slate-800 mb-6">
            <button
              type="button"
              onClick={() => { setMode('login'); setError(''); }}
              className={`flex-1 py-2.5 text-sm font-semibold rounded-lg transition ${
                mode === 'login'
                  ? 'bg-gradient-to-r from-cyan-500/25 to-blue-500/25 text-white border border-cyan-500/35'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Sign In
            </button>
            <button
              type="button"
              onClick={() => { setMode('register'); setError(''); }}
              className={`flex-1 py-2.5 text-sm font-semibold rounded-lg transition ${
                mode === 'register'
                  ? 'bg-gradient-to-r from-cyan-500/25 to-violet-500/25 text-white border border-cyan-500/35'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Register
            </button>
          </div>

          {error && (
            <div className="mb-5 rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 flex items-start gap-2.5 text-sm text-rose-200">
              <AlertCircle className="h-4 w-4 text-rose-400 mt-0.5 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            {mode === 'register' && (
              <div className="grid sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-medium text-slate-300 mb-1.5">Full Name</label>
                  <div className="relative">
                    <User className="h-4 w-4 text-slate-500 absolute left-3.5 top-3" />
                    <input
                      name="full_name"
                      value={form.full_name}
                      onChange={handleChange}
                      placeholder="Jordan Taylor"
                      className="cyber-input pl-10"
                      required
                    />
                  </div>
                </div>
                <div>
                  <label className="block text-xs font-medium text-slate-300 mb-1.5">Username</label>
                  <input
                    name="username"
                    value={form.username}
                    onChange={handleChange}
                    placeholder="jordan_cyber"
                    className="cyber-input"
                    required
                  />
                </div>
              </div>
            )}

            <div>
              <label className="block text-xs font-medium text-slate-300 mb-1.5">Email Address</label>
              <div className="relative">
                <Mail className="h-4 w-4 text-slate-500 absolute left-3.5 top-3" />
                <input
                  type="email"
                  name="email"
                  value={form.email}
                  onChange={handleChange}
                  placeholder="learner@ethicalhack.lab"
                  className="cyber-input pl-10"
                  required
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-medium text-slate-300 mb-1.5">Password</label>
              <div className="relative">
                <Lock className="h-4 w-4 text-slate-500 absolute left-3.5 top-3" />
                <input
                  type="password"
                  name="password"
                  value={form.password}
                  onChange={handleChange}
                  placeholder={mode === 'register' ? 'Min 8 chars, upper, lower & digit' : 'Enter your password'}
                  className="cyber-input pl-10"
                  required
                />
              </div>
            </div>

            {mode === 'register' && (
              <div>
                <label className="block text-xs font-medium text-slate-300 mb-1.5">Current Cybersecurity Level</label>
                <select
                  name="experience_level"
                  value={form.experience_level}
                  onChange={handleChange}
                  className="cyber-input"
                >
                  <option value="beginner">Beginner — Just starting out</option>
                  <option value="intermediate">Intermediate — Familiar with basics</option>
                  <option value="advanced">Advanced — Ready for deep architecture</option>
                </select>
              </div>
            )}

            <button type="submit" disabled={submitting} className="btn-primary w-full py-3 mt-2 text-sm">
              {submitting
                ? 'Authenticating...'
                : mode === 'login'
                ? 'Sign In Securely'
                : 'Create Free Account'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
