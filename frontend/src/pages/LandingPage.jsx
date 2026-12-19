import React from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  BookOpen,
  Bug,
  CheckCircle2,
  DatabaseZap,
  GraduationCap,
  KeyRound,
  Lock,
  MailWarning,
  Network,
  ShieldCheck,
  Sparkles,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';

const LAB_CARDS = [
  {
    icon: KeyRound,
    title: 'Brute-Force Simulator',
    accent: 'text-cyan-400',
    border: 'border-cyan-500/25',
    bg: 'bg-cyan-500/10',
    desc: 'Contrast weak wordlist hits with bounded mathematical entropy estimates for strong passphrases.',
  },
  {
    icon: MailWarning,
    title: 'Phishing Awareness Lab',
    accent: 'text-violet-400',
    border: 'border-violet-500/25',
    bg: 'bg-violet-500/10',
    desc: 'Analyze 12 realistic fictional emails to catch spoofed domains, urgency cues, and risky attachments.',
  },
  {
    icon: DatabaseZap,
    title: 'SQL Injection Lab',
    accent: 'text-blue-400',
    border: 'border-blue-500/25',
    bg: 'bg-blue-500/10',
    desc: 'Test side-by-side insecure vs parameterized queries inside an isolated read-only sandbox database.',
  },
  {
    icon: Network,
    title: 'Network Security Lab',
    accent: 'text-emerald-400',
    border: 'border-emerald-500/25',
    bg: 'bg-emerald-500/10',
    desc: 'Inspect fictional subnet devices, TCP/UDP ports, and watch firewall policies close exposed risks.',
  },
  {
    icon: Bug,
    title: 'Malware & Keylogger Lab',
    accent: 'text-amber-400',
    border: 'border-amber-500/25',
    bg: 'bg-amber-500/10',
    desc: 'Learn how malware spreads and see a safe in-page visual demo explaining keylogger privacy risks.',
  },
  {
    icon: GraduationCap,
    title: '3-Tier Cyber Quizzes',
    accent: 'text-rose-400',
    border: 'border-rose-500/25',
    bg: 'bg-rose-500/10',
    desc: '36 timed questions across Beginner, Intermediate, and Advanced levels with full explanations.',
  },
];

export default function LandingPage() {
  const { user } = useAuth();

  return (
    <div className="min-h-screen bg-[#040814] cyber-grid text-slate-100">
      {/* Top Navbar */}
      <header className="sticky top-0 z-30 border-b border-slate-800/70 bg-[#040814]/80 backdrop-blur-xl">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <img
              src="/logo-mark.png"
              alt="ETHICALHACK LAB logo"
              width={40}
              height={40}
              decoding="async"
              className="h-10 w-10 object-contain shrink-0 drop-shadow-[0_0_12px_rgba(16,185,129,0.35)]"
            />
            <span className="text-base font-extrabold tracking-wide text-white">
              ETHICALHACK <span className="text-emerald-400">LAB</span>
            </span>
          </div>

          <div className="flex items-center gap-3">
            <a href="#modules" className="hidden md:inline text-sm text-slate-300 hover:text-white transition">
              Virtual Labs
            </a>
            <a href="#safety" className="hidden md:inline text-sm text-slate-300 hover:text-white transition">
              Safety Pledge
            </a>
            {user ? (
              <Link to="/dashboard" className="btn-primary py-2 px-4 text-xs sm:text-sm">
                Open Dashboard <ArrowRight className="h-4 w-4" />
              </Link>
            ) : (
              <>
                <Link to="/auth" className="btn-secondary py-2 px-4 text-xs sm:text-sm">
                  Sign In
                </Link>
                <Link to="/auth?mode=register" className="btn-primary py-2 px-4 text-xs sm:text-sm">
                  Start Free <ArrowRight className="h-4 w-4" />
                </Link>
              </>
            )}
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-16 sm:pt-24 pb-16">
        <div className="grid lg:grid-cols-12 gap-10 items-center">
          <div className="lg:col-span-7 space-y-6 animate-fade-up">
            <div className="inline-flex items-center gap-2 rounded-full border border-cyan-500/30 bg-cyan-500/10 px-3.5 py-1.5 text-xs font-semibold text-cyan-300">
              <Sparkles className="h-3.5 w-3.5" />
              Safe, Interactive Ethical Hacking Awareness Platform
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold leading-[1.08] tracking-tight text-white">
              Master Cyber Defense Inside a{' '}
              <span className="bg-gradient-to-r from-cyan-400 via-blue-400 to-violet-400 bg-clip-text text-transparent">
                Controlled Sandbox
              </span>
            </h1>
            <p className="text-base sm:text-lg text-slate-300 max-w-2xl leading-relaxed">
              Learn how brute-force attacks, phishing scams, SQL injection, open ports, and keyloggers work — and how to stop them cold — through hands-on, 100% local simulations designed for students and everyday users.
            </p>
            <div className="flex flex-wrap gap-3 pt-2">
              <Link to={user ? '/dashboard' : '/auth?mode=register'} className="btn-primary px-6 py-3.5 text-base">
                Launch Training Labs <ArrowRight className="h-4 w-4" />
              </Link>
              <Link to="/auth" className="btn-secondary px-6 py-3.5 text-base">
                Sign In With Demo Account
              </Link>
            </div>
            <div className="flex flex-wrap items-center gap-6 pt-4 text-xs sm:text-sm text-slate-400">
              <span className="flex items-center gap-1.5"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> 5 Interactive Virtual Labs</span>
              <span className="flex items-center gap-1.5"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> 11 Learning Center Guides</span>
              <span className="flex items-center gap-1.5"><CheckCircle2 className="h-4 w-4 text-emerald-400" /> 36 Graded Quiz Questions</span>
            </div>
          </div>

          {/* Hero Preview Terminal Card */}
          <div className="lg:col-span-5">
            <div className="glass-card rounded-3xl p-6 border-cyan-500/30 shadow-glow-blue space-y-4">
              <div className="flex items-center justify-between border-b border-slate-800 pb-3">
                <div className="flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-full bg-rose-500/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-amber-400/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-emerald-400/80" />
                </div>
                <span className="text-[11px] font-mono text-cyan-300">sandbox://ethicalhack-lab</span>
              </div>
              <div className="font-mono text-xs sm:text-[13px] space-y-2.5 text-slate-300">
                <p><span className="text-emerald-400">[OK]</span> Isolated SQLite sandbox verified</p>
                <p><span className="text-cyan-400">[LAB]</span> Brute-force simulator: <span className="text-amber-300">bounded math</span></p>
                <p><span className="text-violet-400">[LAB]</span> Phishing inbox loaded: <span className="text-white">12 fictional emails</span></p>
                <p><span className="text-blue-400">[LAB]</span> SQLi demo DB: <span className="text-emerald-300">read-only mode</span></p>
                <p><span className="text-emerald-400">[RBAC]</span> Scrypt hashing + role authorization active</p>
              </div>
              <div className="grid grid-cols-3 gap-3 pt-2">
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className="text-xl font-extrabold text-cyan-400">10</p>
                  <p className="text-[10px] uppercase tracking-wider text-slate-400 mt-0.5">Modules</p>
                </div>
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className="text-xl font-extrabold text-violet-400">12</p>
                  <p className="text-[10px] uppercase tracking-wider text-slate-400 mt-0.5">Pages</p>
                </div>
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className="text-xl font-extrabold text-emerald-400">100%</p>
                  <p className="text-[10px] uppercase tracking-wider text-slate-400 mt-0.5">Safe Local</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Modules Grid */}
      <section id="modules" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <p className="text-xs font-bold uppercase tracking-[0.2em] text-cyan-400 mb-2">Platform Curriculum</p>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-white">Hands-On Cybersecurity Training Modules</h2>
          <p className="text-sm sm:text-base text-slate-400 mt-3">
            Every lab combines visual interaction, real defensive takeaways, and instant progress tracking backed by SQLite.
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
          {LAB_CARDS.map((card) => {
            const Icon = card.icon;
            return (
              <div key={card.title} className={`glass-card glass-card-hover rounded-2xl p-6 border ${card.border}`}>
                <div className={`h-12 w-12 rounded-xl ${card.bg} border ${card.border} flex items-center justify-center mb-4`}>
                  <Icon className={`h-6 w-6 ${card.accent}`} />
                </div>
                <h3 className="text-lg font-bold text-white mb-2">{card.title}</h3>
                <p className="text-sm text-slate-400 leading-relaxed">{card.desc}</p>
              </div>
            );
          })}
        </div>
      </section>

      {/* Ethical & Safety Pledge */}
      <section id="safety" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 pb-20">
        <div className="glass-card rounded-3xl p-8 sm:p-10 border-emerald-500/25 flex flex-col lg:flex-row items-start lg:items-center justify-between gap-8">
          <div className="space-y-3 max-w-2xl">
            <div className="inline-flex items-center gap-2 text-emerald-300 text-xs font-bold uppercase tracking-wider">
              <Lock className="h-4 w-4" /> Strictly Ethical & Educational
            </div>
            <h3 className="text-2xl sm:text-3xl font-bold text-white">Built for Safe Awareness, Never Real Exploitation</h3>
            <p className="text-sm text-slate-300 leading-relaxed">
              ETHICALHACK LAB never contacts external networks, never logs keystrokes, never stores plaintext passwords, and never performs real credential cracking. Every scenario runs on fictional local training data inside isolated sandboxes.
            </p>
          </div>
          <div className="flex flex-col sm:flex-row gap-3 shrink-0">
            <Link to="/auth?mode=register" className="btn-primary px-6 py-3">
              <ShieldCheck className="h-4 w-4" /> Create Learner Account
            </Link>
            <Link to="/auth" className="btn-secondary px-6 py-3">
              <BookOpen className="h-4 w-4" /> Explore Curriculum
            </Link>
          </div>
        </div>
      </section>

      <footer className="border-t border-slate-800/70 py-6 text-center text-xs text-slate-500 px-4">
        ETHICALHACK LAB — Interactive Ethical Hacking & Cybersecurity Awareness Platform (Educational Simulation Only)
      </footer>
    </div>
  );
}
