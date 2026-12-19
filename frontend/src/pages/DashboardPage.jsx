import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import '../lib/chartSetup';
import { Bar, Doughnut, Line } from 'react-chartjs-2';
import {
  ArrowRight,
  Award,
  BookOpen,
  Bug,
  CheckCircle2,
  Clock,
  DatabaseZap,
  Flame,
  KeyRound,
  Lightbulb,
  MailWarning,
  Network,
  Sparkles,
  Target,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useAuth } from '../context/AuthContext';
import LoadingSpinner from '../components/LoadingSpinner';

const ICON_MAP = { KeyRound, MailWarning, DatabaseZap, Network, Bug, BookOpen };

export default function DashboardPage() {
  const { user } = useAuth();
  const [data, setData] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    apiRequest('/api/dashboard')
      .then(setData)
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return <div className="glass-card rounded-2xl p-6 text-rose-300 border-rose-500/30">{error}</div>;
  }
  if (!data) return <LoadingSpinner label="Loading your cybersecurity telemetry..." />;

  const { summary, charts, recent_activities, recommended_modules, tip_of_day, quick_labs } = data;

  const doughnutData = {
    labels: ['Completed', 'Remaining'],
    datasets: [
      {
        data: [summary.completed_modules, Math.max(0, summary.total_modules - summary.completed_modules)],
        backgroundColor: ['#06b6d4', 'rgba(30, 41, 59, 0.8)'],
        borderColor: ['#22d3ee', 'rgba(51, 65, 85, 0.5)'],
        borderWidth: 1.5,
      },
    ],
  };

  const quizBarData = {
    labels: ['Beginner', 'Intermediate', 'Advanced'],
    datasets: [
      {
        label: 'Best Score (%)',
        data: [
          charts.quiz_by_level.beginner || 0,
          charts.quiz_by_level.intermediate || 0,
          charts.quiz_by_level.advanced || 0,
        ],
        backgroundColor: ['rgba(6, 182, 212, 0.75)', 'rgba(59, 130, 246, 0.75)', 'rgba(139, 92, 246, 0.75)'],
        borderRadius: 8,
        borderSkipped: false,
      },
    ],
  };

  const trendData = {
    labels: charts.quiz_trend.length ? charts.quiz_trend.map((p) => p.label) : ['No attempts yet'],
    datasets: [
      {
        label: 'Quiz Score (%)',
        data: charts.quiz_trend.length ? charts.quiz_trend.map((p) => p.score) : [0],
        borderColor: '#06b6d4',
        backgroundColor: 'rgba(6, 182, 212, 0.14)',
        fill: true,
        tension: 0.35,
        pointBackgroundColor: '#8b5cf6',
        pointRadius: 4,
      },
    ],
  };

  const baseChartOpts = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { display: false },
      tooltip: { backgroundColor: '#0f172a', borderColor: '#06b6d4', borderWidth: 1 },
    },
    scales: {
      y: {
        beginAtZero: true,
        max: 100,
        grid: { color: 'rgba(51, 65, 85, 0.35)' },
        ticks: { color: '#94a3b8', font: { size: 11 } },
      },
      x: {
        grid: { display: false },
        ticks: { color: '#94a3b8', font: { size: 11 } },
      },
    },
  };

  return (
    <div className="space-y-6">
      {/* Welcome Banner */}
      <div className="glass-card rounded-3xl p-6 sm:p-8 border-cyan-500/25 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div>
          <p className="text-xs font-bold uppercase tracking-[0.18em] text-cyan-400 mb-1.5">Command Center</p>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white">
            Welcome back, <span className="text-cyan-300">{user?.full_name?.split(' ')[0]}</span>
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Continue practicing inside your isolated ethical hacking labs. You've completed{' '}
            <span className="text-white font-semibold">{summary.completed_modules} of {summary.total_modules}</span>{' '}
            modules and earned <span className="text-amber-300 font-semibold">{summary.total_xp} XP</span>.
          </p>
        </div>
        <div className="flex flex-wrap gap-3">
          <Link to="/labs/brute-force" className="btn-primary">
            <KeyRound className="h-4 w-4" /> Open Brute-Force Lab
          </Link>
          <Link to="/quiz" className="btn-secondary">
            Take a Quiz <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      </div>

      {/* KPI Stat Cards */}
      <div className="grid sm:grid-cols-2 xl:grid-cols-4 gap-4">
        {[
          {
            label: 'Learning Progress',
            value: `${summary.progress_percent}%`,
            sub: `${summary.completed_modules}/${summary.total_modules} modules completed`,
            icon: Target,
            color: 'text-cyan-400',
            bg: 'bg-cyan-500/10 border-cyan-500/25',
            bar: summary.progress_percent,
          },
          {
            label: 'Quiz Performance',
            value: `${summary.avg_quiz_score}%`,
            sub: `${summary.quiz_attempts_count} total quiz attempt(s)`,
            icon: Award,
            color: 'text-violet-400',
            bg: 'bg-violet-500/10 border-violet-500/25',
            bar: summary.avg_quiz_score,
          },
          {
            label: 'Lessons Completed',
            value: `${summary.completed_topics}/${summary.total_topics}`,
            sub: 'Learning Center guides',
            icon: BookOpen,
            color: 'text-blue-400',
            bg: 'bg-blue-500/10 border-blue-500/25',
            bar: summary.total_topics ? (summary.completed_topics / summary.total_topics) * 100 : 0,
          },
          {
            label: 'Badges & XP',
            value: `${summary.total_xp} XP`,
            sub: `${summary.badges_earned} badge(s) unlocked`,
            icon: Flame,
            color: 'text-amber-400',
            bg: 'bg-amber-500/10 border-amber-500/25',
            bar: Math.min(100, (summary.badges_earned / 10) * 100),
          },
        ].map((kpi) => {
          const Icon = kpi.icon;
          return (
            <div key={kpi.label} className="glass-card rounded-2xl p-5 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-xs font-medium text-slate-400">{kpi.label}</span>
                <div className={`h-9 w-9 rounded-xl border flex items-center justify-center ${kpi.bg}`}>
                  <Icon className={`h-4 w-4 ${kpi.color}`} />
                </div>
              </div>
              <div>
                <p className="text-2xl font-extrabold text-white">{kpi.value}</p>
                <p className="text-xs text-slate-400 mt-0.5">{kpi.sub}</p>
              </div>
              <div className="h-1.5 w-full rounded-full bg-slate-800 overflow-hidden">
                <div
                  className="h-full rounded-full bg-gradient-to-r from-cyan-400 via-blue-500 to-violet-500 transition-all duration-500"
                  style={{ width: `${Math.max(4, Math.min(100, kpi.bar))}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>

      {/* Charts Row */}
      <div className="grid lg:grid-cols-12 gap-5">
        <div className="lg:col-span-4 glass-card rounded-2xl p-5 flex flex-col">
          <h3 className="text-sm font-bold text-white mb-1">Overall Module Completion</h3>
          <p className="text-xs text-slate-400 mb-4">Labs, quizzes, and curriculum progress</p>
          <div className="h-52 relative flex items-center justify-center">
            <Doughnut
              data={doughnutData}
              options={{
                cutout: '72%',
                maintainAspectRatio: false,
                plugins: { legend: { position: 'bottom', labels: { color: '#cbd5e1', boxWidth: 12 } } },
              }}
            />
            <div className="absolute inset-0 flex flex-col items-center justify-center pb-6 pointer-events-none">
              <span className="text-3xl font-extrabold text-white">{summary.progress_percent}%</span>
              <span className="text-[10px] uppercase tracking-wider text-slate-400">Complete</span>
            </div>
          </div>
        </div>

        <div className="lg:col-span-4 glass-card rounded-2xl p-5">
          <h3 className="text-sm font-bold text-white mb-1">Best Quiz Score by Tier</h3>
          <p className="text-xs text-slate-400 mb-4">Highest score recorded per difficulty</p>
          <div className="h-52">
            <Bar data={quizBarData} options={baseChartOpts} />
          </div>
        </div>

        <div className="lg:col-span-4 glass-card rounded-2xl p-5">
          <h3 className="text-sm font-bold text-white mb-1">Quiz Score Trend</h3>
          <p className="text-xs text-slate-400 mb-4">Recent assessment trajectory</p>
          <div className="h-52">
            <Line data={trendData} options={baseChartOpts} />
          </div>
        </div>
      </div>

      {/* Quick Access Virtual Labs */}
      <div className="glass-card rounded-2xl p-5 sm:p-6">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-base font-bold text-white">Quick Access to Virtual Labs</h3>
          <Link to="/learning-center" className="text-xs font-semibold text-cyan-400 hover:text-cyan-300">
            Browse Learning Center →
          </Link>
        </div>
        <div className="grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
          {quick_labs.map((lab) => {
            const Icon = ICON_MAP[lab.icon_name] || Sparkles;
            return (
              <Link
                key={lab.slug}
                to={lab.route_path}
                className="rounded-xl border border-slate-800 bg-slate-950/60 p-4 hover:border-cyan-500/45 hover:bg-slate-900/70 transition flex flex-col justify-between gap-3"
              >
                <div className="flex items-center justify-between">
                  <Icon className="h-5 w-5 text-cyan-400" />
                  {lab.completed && <CheckCircle2 className="h-4 w-4 text-emerald-400" />}
                </div>
                <div>
                  <p className="text-sm font-semibold text-white leading-snug">{lab.title}</p>
                  <p className="text-[11px] text-slate-400 capitalize mt-1">{lab.difficulty}</p>
                </div>
              </Link>
            );
          })}
        </div>
      </div>

      {/* Tip of the day, Recommended Modules, Recent Activity */}
      <div className="grid lg:grid-cols-12 gap-5">
        <div className="lg:col-span-5 space-y-5">
          {tip_of_day && (
            <div className="glass-card rounded-2xl p-6 border-amber-500/25 bg-gradient-to-br from-amber-500/5 to-transparent">
              <div className="flex items-center gap-2 text-amber-300 text-xs font-bold uppercase tracking-wider mb-2">
                <Lightbulb className="h-4 w-4" /> Cybersecurity Tip of the Day • {tip_of_day.category}
              </div>
              <h4 className="text-base font-bold text-white mb-2">{tip_of_day.title}</h4>
              <p className="text-sm text-slate-300 leading-relaxed">{tip_of_day.content}</p>
            </div>
          )}

          <div className="glass-card rounded-2xl p-6">
            <h3 className="text-base font-bold text-white mb-4">Recent Activity</h3>
            {recent_activities.length === 0 ? (
              <p className="text-sm text-slate-400">No activity recorded yet. Start a virtual lab to earn XP!</p>
            ) : (
              <ul className="space-y-3">
                {recent_activities.map((a, i) => (
                  <li key={i} className="flex items-start gap-3 text-sm border-b border-slate-800/60 pb-2.5 last:border-0 last:pb-0">
                    <Clock className="h-4 w-4 text-cyan-400 mt-0.5 shrink-0" />
                    <div className="min-w-0 flex-1">
                      <p className="text-slate-200 leading-snug">{a.description}</p>
                      <p className="text-[11px] text-slate-500 mt-0.5">
                        {new Date(a.created_at.replace(' ', 'T') + 'Z').toLocaleString()}
                      </p>
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>

        <div className="lg:col-span-7 glass-card rounded-2xl p-6">
          <h3 className="text-base font-bold text-white mb-1">Recommended Next Modules</h3>
          <p className="text-xs text-slate-400 mb-4">Continue building well-rounded defensive skills</p>
          {recommended_modules.length === 0 ? (
            <div className="rounded-2xl border border-emerald-500/30 bg-emerald-500/10 p-6 text-center">
              <CheckCircle2 className="h-10 w-10 text-emerald-400 mx-auto mb-2" />
              <p className="text-base font-bold text-white">All Modules Completed!</p>
              <p className="text-sm text-slate-300 mt-1">Retake quizzes to sharpen your highest scores.</p>
            </div>
          ) : (
            <div className="space-y-3">
              {recommended_modules.map((mod) => (
                <div
                  key={mod.slug}
                  className="rounded-2xl border border-slate-800 bg-slate-950/60 p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:border-cyan-500/35 transition"
                >
                  <div>
                    <div className="flex items-center gap-2 flex-wrap mb-1">
                      <span className="badge-pill bg-cyan-500/10 text-cyan-300 border border-cyan-500/20 capitalize">
                        {mod.difficulty}
                      </span>
                      <span className="text-[11px] text-slate-400">{mod.category} • ~{mod.duration_minutes} min</span>
                    </div>
                    <h4 className="text-base font-bold text-white">{mod.title}</h4>
                    <p className="text-xs text-slate-400 mt-1 leading-relaxed">{mod.description}</p>
                  </div>
                  <Link to={mod.route_path} className="btn-secondary shrink-0 text-xs py-2 px-3.5">
                    Start <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
