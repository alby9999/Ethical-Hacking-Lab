import React, { useEffect, useState } from 'react';
import '../lib/chartSetup';
import { Bar } from 'react-chartjs-2';
import {
  BookOpen,
  Plus,
  ShieldCheck,
  Trash2,
  Users,
  BarChart3,
  HelpCircle,
  Edit3,
  X,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';
import LoadingSpinner from '../components/LoadingSpinner';

const EMPTY_Q = {
  level: 'beginner',
  category: 'General Security',
  question_text: '',
  options: ['', '', '', ''],
  correct_index: 0,
  explanation: '',
};

export default function AdminDashboardPage() {
  const { notify } = useToast();
  const [tab, setTab] = useState('overview');
  const [stats, setStats] = useState(null);
  const [users, setUsers] = useState([]);
  const [questions, setQuestions] = useState([]);
  const [modules, setModules] = useState([]);
  const [loading, setLoading] = useState(true);

  const [editingQ, setEditingQ] = useState(null); // null = closed, object = create/edit
  const [editingMod, setEditingMod] = useState(null);

  const loadAll = async () => {
    setLoading(true);
    try {
      const [s, u, q, m] = await Promise.all([
        apiRequest('/api/admin/stats'),
        apiRequest('/api/admin/users'),
        apiRequest('/api/admin/questions'),
        apiRequest('/api/admin/modules'),
      ]);
      setStats(s);
      setUsers(u.users || []);
      setQuestions(q.questions || []);
      setModules(m.modules || []);
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAll();
  }, []);

  if (loading || !stats) return <LoadingSpinner label="Loading administrator console..." />;

  const saveQuestion = async (e) => {
    e.preventDefault();
    try {
      if (editingQ.id) {
        await apiRequest(`/api/admin/questions/${editingQ.id}`, {
          method: 'PUT',
          body: editingQ,
        });
        notify('Quiz question updated.', 'success');
      } else {
        await apiRequest('/api/admin/questions', {
          method: 'POST',
          body: editingQ,
        });
        notify('New quiz question added.', 'success');
      }
      setEditingQ(null);
      loadAll();
    } catch (err) {
      notify(err.message, 'error');
    }
  };

  const deleteQuestion = async (qid) => {
    try {
      await apiRequest(`/api/admin/questions/${qid}`, { method: 'DELETE' });
      notify('Quiz question deleted.', 'info');
      setQuestions((prev) => prev.filter((q) => q.id !== qid));
    } catch (err) {
      notify(err.message, 'error');
    }
  };

  const saveModule = async (e) => {
    e.preventDefault();
    try {
      await apiRequest(`/api/admin/modules/${editingMod.id}`, {
        method: 'PUT',
        body: editingMod,
      });
      notify('Module updated.', 'success');
      setEditingMod(null);
      loadAll();
    } catch (err) {
      notify(err.message, 'error');
    }
  };

  const popChartData = {
    labels: stats.module_popularity.map((m) => m.title.replace('Cybersecurity ', '').replace(' Awareness', '')),
    datasets: [
      {
        label: 'Completions',
        data: stats.module_popularity.map((m) => m.completions),
        backgroundColor: 'rgba(139, 92, 246, 0.72)',
        borderRadius: 6,
      },
    ],
  };

  return (
    <div className="space-y-6">
      <div className="glass-card rounded-3xl p-6 border-violet-500/35 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-violet-500/20 text-violet-200 border border-violet-500/35 mb-2">
            Module 10 • RBAC-Protected Console
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <ShieldCheck className="h-7 w-7 text-violet-400" /> Administrator Dashboard
          </h1>
          <p className="text-sm text-slate-400 mt-1">
            Monitor learner adoption, quiz performance, manage question banks, and configure training modules.
          </p>
        </div>

        <div className="flex flex-wrap gap-2">
          {[
            { id: 'overview', label: 'Overview', icon: BarChart3 },
            { id: 'users', label: 'Users', icon: Users },
            { id: 'questions', label: 'Quiz Bank', icon: HelpCircle },
            { id: 'modules', label: 'Modules', icon: BookOpen },
          ].map((t) => {
            const Icon = t.icon;
            return (
              <button
                key={t.id}
                onClick={() => setTab(t.id)}
                className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold border transition ${
                  tab === t.id
                    ? 'bg-violet-500/25 border-violet-400 text-white'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:text-white'
                }`}
              >
                <Icon className="h-3.5 w-3.5" /> {t.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* KPI Row */}
      <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'Registered Users', value: stats.kpis.total_users, color: 'text-cyan-300' },
          { label: 'Active Quiz Questions', value: stats.kpis.total_questions, color: 'text-violet-300' },
          { label: 'Total Quiz Attempts', value: stats.kpis.total_quiz_attempts, color: 'text-blue-300' },
          { label: 'Avg Platform Quiz Score', value: `${stats.kpis.avg_quiz_score}%`, color: 'text-emerald-300' },
        ].map((k) => (
          <div key={k.label} className="glass-card rounded-2xl p-5">
            <p className="text-xs text-slate-400">{k.label}</p>
            <p className={`text-3xl font-extrabold mt-1 ${k.color}`}>{k.value}</p>
          </div>
        ))}
      </div>

      {/* TAB: OVERVIEW */}
      {tab === 'overview' && (
        <div className="grid lg:grid-cols-12 gap-5">
          <div className="lg:col-span-7 glass-card rounded-2xl p-6">
            <h3 className="text-base font-bold text-white mb-4">Module Completion Breakdown</h3>
            <div className="h-72">
              <Bar
                data={popChartData}
                options={{
                  responsive: true,
                  maintainAspectRatio: false,
                  plugins: { legend: { display: false } },
                  scales: {
                    y: { beginAtZero: true, ticks: { stepSize: 1, color: '#94a3b8' }, grid: { color: 'rgba(51,65,85,0.35)' } },
                    x: { ticks: { color: '#94a3b8', font: { size: 10 } }, grid: { display: false } },
                  },
                }}
              />
            </div>
          </div>

          <div className="lg:col-span-5 glass-card rounded-2xl p-6">
            <h3 className="text-base font-bold text-white mb-4">Recent Platform Activity</h3>
            <ul className="space-y-2.5 max-h-72 overflow-y-auto pr-1">
              {stats.recent_activity.map((a, idx) => (
                <li key={idx} className="rounded-xl bg-slate-950/60 border border-slate-800 p-3 text-xs">
                  <p className="text-slate-200">
                    <strong className="text-cyan-300">@{a.username}</strong> — {a.description}
                  </p>
                  <p className="text-[10px] text-slate-500 mt-1">
                    {new Date(a.created_at.replace(' ', 'T') + 'Z').toLocaleString()}
                  </p>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}

      {/* TAB: USERS */}
      {tab === 'users' && (
        <div className="glass-card rounded-2xl p-6 overflow-x-auto">
          <h3 className="text-base font-bold text-white mb-4">Registered Accounts ({users.length})</h3>
          <table className="w-full text-left text-xs min-w-[680px]">
            <thead className="text-slate-400 uppercase text-[10px] border-b border-slate-800">
              <tr>
                <th className="py-2.5 px-3">Learner</th>
                <th className="py-2.5 px-3">Email</th>
                <th className="py-2.5 px-3">Role</th>
                <th className="py-2.5 px-3">Level</th>
                <th className="py-2.5 px-3">Modules Done</th>
                <th className="py-2.5 px-3">Avg Quiz</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {users.map((u) => (
                <tr key={u.id}>
                  <td className="py-3 px-3">
                    <p className="font-bold text-white">{u.full_name}</p>
                    <p className="text-[10px] text-slate-500">@{u.username}</p>
                  </td>
                  <td className="py-3 px-3 text-slate-300">{u.email}</td>
                  <td className="py-3 px-3">
                    <span
                      className={`badge-pill capitalize ${
                        u.role === 'admin'
                          ? 'bg-violet-500/20 text-violet-200 border border-violet-500/40'
                          : 'bg-cyan-500/15 text-cyan-200 border border-cyan-500/25'
                      }`}
                    >
                      {u.role}
                    </span>
                  </td>
                  <td className="py-3 px-3 capitalize text-slate-300">{u.experience_level}</td>
                  <td className="py-3 px-3 text-white font-semibold">{u.completed_modules}</td>
                  <td className="py-3 px-3 text-emerald-300 font-semibold">
                    {u.avg_quiz_score !== null ? `${u.avg_quiz_score}%` : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* TAB: QUIZ BANK */}
      {tab === 'questions' && (
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-white">Manage Quiz Questions ({questions.length})</h3>
            <button onClick={() => setEditingQ({ ...EMPTY_Q, options: ['', '', '', ''] })} className="btn-primary text-xs py-2">
              <Plus className="h-4 w-4" /> Add Question
            </button>
          </div>

          <div className="space-y-2.5">
            {questions.map((q) => (
              <div key={q.id} className="glass-card rounded-2xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div className="min-w-0">
                  <div className="flex items-center gap-2 flex-wrap mb-1">
                    <span className="badge-pill bg-slate-800 text-cyan-300 capitalize">{q.level}</span>
                    <span className="text-[11px] text-slate-400">{q.category}</span>
                  </div>
                  <p className="text-sm font-semibold text-white">{q.question_text}</p>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <button
                    onClick={() => setEditingQ({ ...q, options: [...q.options] })}
                    className="btn-secondary text-xs py-1.5 px-3"
                  >
                    <Edit3 className="h-3.5 w-3.5" /> Edit
                  </button>
                  <button onClick={() => deleteQuestion(q.id)} className="btn-danger py-1.5 px-3">
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* TAB: MODULES */}
      {tab === 'modules' && (
        <div className="grid md:grid-cols-2 gap-4">
          {modules.map((m) => (
            <div key={m.id} className="glass-card rounded-2xl p-5 flex flex-col justify-between gap-4">
              <div>
                <div className="flex items-center justify-between gap-2 mb-1">
                  <span className="badge-pill bg-cyan-500/15 text-cyan-300 capitalize">{m.difficulty}</span>
                  <span className={`text-[10px] font-bold uppercase ${m.is_active ? 'text-emerald-400' : 'text-rose-400'}`}>
                    {m.is_active ? 'Active' : 'Hidden'}
                  </span>
                </div>
                <h4 className="text-base font-bold text-white">{m.title}</h4>
                <p className="text-xs text-slate-400 mt-1">{m.description}</p>
              </div>
              <button onClick={() => setEditingMod({ ...m })} className="btn-secondary text-xs py-2 self-start">
                <Edit3 className="h-3.5 w-3.5" /> Edit Module
              </button>
            </div>
          ))}
        </div>
      )}

      {/* Question Editor Modal */}
      {editingQ && (
        <div className="fixed inset-0 z-50 bg-black/75 backdrop-blur-sm flex items-center justify-center p-4">
          <form onSubmit={saveQuestion} className="glass-card rounded-3xl p-6 max-w-xl w-full space-y-3.5 max-h-[90vh] overflow-y-auto border-violet-500/40">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-bold text-white">{editingQ.id ? 'Edit Quiz Question' : 'Add Quiz Question'}</h3>
              <button type="button" onClick={() => setEditingQ(null)} className="text-slate-400 hover:text-white">
                <X className="h-5 w-5" />
              </button>
            </div>
            <div className="grid grid-cols-2 gap-3">
              <select
                value={editingQ.level}
                onChange={(e) => setEditingQ((p) => ({ ...p, level: e.target.value }))}
                className="cyber-input"
              >
                <option value="beginner">Beginner</option>
                <option value="intermediate">Intermediate</option>
                <option value="advanced">Advanced</option>
              </select>
              <input
                value={editingQ.category}
                onChange={(e) => setEditingQ((p) => ({ ...p, category: e.target.value }))}
                placeholder="Category"
                className="cyber-input"
                required
              />
            </div>
            <textarea
              rows={2}
              value={editingQ.question_text}
              onChange={(e) => setEditingQ((p) => ({ ...p, question_text: e.target.value }))}
              placeholder="Question prompt"
              className="cyber-input"
              required
            />
            {editingQ.options.map((opt, idx) => (
              <div key={idx} className="flex items-center gap-2">
                <input
                  type="radio"
                  name="correct_idx"
                  checked={editingQ.correct_index === idx}
                  onChange={() => setEditingQ((p) => ({ ...p, correct_index: idx }))}
                />
                <input
                  value={opt}
                  onChange={(e) => {
                    const next = [...editingQ.options];
                    next[idx] = e.target.value;
                    setEditingQ((p) => ({ ...p, options: next }));
                  }}
                  placeholder={`Option ${idx + 1} (select radio if correct)`}
                  className="cyber-input py-2 text-xs"
                  required
                />
              </div>
            ))}
            <textarea
              rows={2}
              value={editingQ.explanation}
              onChange={(e) => setEditingQ((p) => ({ ...p, explanation: e.target.value }))}
              placeholder="Explanation shown after submission"
              className="cyber-input"
              required
            />
            <div className="flex justify-end gap-2 pt-2">
              <button type="button" onClick={() => setEditingQ(null)} className="btn-secondary">Cancel</button>
              <button type="submit" className="btn-primary">Save Question</button>
            </div>
          </form>
        </div>
      )}

      {/* Module Editor Modal */}
      {editingMod && (
        <div className="fixed inset-0 z-50 bg-black/75 backdrop-blur-sm flex items-center justify-center p-4">
          <form onSubmit={saveModule} className="glass-card rounded-3xl p-6 max-w-lg w-full space-y-4 border-cyan-500/40">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-bold text-white">Edit Learning Module</h3>
              <button type="button" onClick={() => setEditingMod(null)} className="text-slate-400 hover:text-white">
                <X className="h-5 w-5" />
              </button>
            </div>
            <input
              value={editingMod.title}
              onChange={(e) => setEditingMod((p) => ({ ...p, title: e.target.value }))}
              className="cyber-input"
              required
            />
            <textarea
              rows={3}
              value={editingMod.description}
              onChange={(e) => setEditingMod((p) => ({ ...p, description: e.target.value }))}
              className="cyber-input"
              required
            />
            <div className="grid grid-cols-2 gap-3">
              <select
                value={editingMod.difficulty}
                onChange={(e) => setEditingMod((p) => ({ ...p, difficulty: e.target.value }))}
                className="cyber-input"
              >
                <option value="beginner">Beginner</option>
                <option value="intermediate">Intermediate</option>
                <option value="advanced">Advanced</option>
              </select>
              <input
                type="number"
                min={5}
                max={240}
                value={editingMod.duration_minutes}
                onChange={(e) => setEditingMod((p) => ({ ...p, duration_minutes: Number(e.target.value) }))}
                className="cyber-input"
              />
            </div>
            <label className="flex items-center gap-2 text-xs text-slate-300">
              <input
                type="checkbox"
                checked={Boolean(editingMod.is_active)}
                onChange={(e) => setEditingMod((p) => ({ ...p, is_active: e.target.checked ? 1 : 0 }))}
              />
              Module visible to learners
            </label>
            <div className="flex justify-end gap-2">
              <button type="button" onClick={() => setEditingMod(null)} className="btn-secondary">Cancel</button>
              <button type="submit" className="btn-primary">Save Module</button>
            </div>
          </form>
        </div>
      )}
    </div>
  );
}
