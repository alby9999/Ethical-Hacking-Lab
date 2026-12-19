import React, { useEffect, useState } from 'react';
import { Award, CheckCircle2, Flame, Save, Shield, UserCircle } from 'lucide-react';
import { apiRequest } from '../api/client';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../components/CyberToast';
import BadgeCard from '../components/BadgeCard';
import LoadingSpinner from '../components/LoadingSpinner';

const COLORS = ['#06b6d4', '#3b82f6', '#8b5cf6', '#10b981', '#f59e0b', '#ec4899'];

export default function ProfilePage() {
  const { setUser } = useAuth();
  const { notify } = useToast();
  const [profile, setProfile] = useState(null);
  const [form, setForm] = useState({ full_name: '', bio: '', experience_level: 'beginner', avatar_color: '#06b6d4' });
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    apiRequest('/api/auth/profile')
      .then((d) => {
        setProfile(d);
        setForm({
          full_name: d.user.full_name,
          bio: d.user.bio || '',
          experience_level: d.user.experience_level,
          avatar_color: d.user.avatar_color || '#06b6d4',
        });
      })
      .catch((err) => notify(err.message, 'error'));
  }, [notify]);

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      const data = await apiRequest('/api/auth/profile', {
        method: 'PUT',
        body: form,
      });
      setUser(data.user);
      setProfile((prev) => ({ ...prev, user: data.user }));
      notify('Profile updated successfully.', 'success');
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setSaving(false);
    }
  };

  if (!profile) return <LoadingSpinner label="Loading learner profile..." />;

  return (
    <div className="space-y-6">
      {/* Header Summary */}
      <div className="glass-card rounded-3xl p-6 sm:p-8 border-cyan-500/25 flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div className="flex items-center gap-4">
          <div
            className="h-16 w-16 rounded-2xl flex items-center justify-center text-white text-2xl font-extrabold border border-white/15 shrink-0"
            style={{ backgroundColor: profile.user.avatar_color }}
          >
            {profile.user.full_name.slice(0, 1).toUpperCase()}
          </div>
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <h1 className="text-2xl font-extrabold text-white">{profile.user.full_name}</h1>
              <span className="badge-pill bg-violet-500/15 text-violet-300 border border-violet-500/30 capitalize">
                <Shield className="h-3 w-3" /> {profile.user.role}
              </span>
            </div>
            <p className="text-sm text-slate-400">@{profile.user.username} • {profile.user.email}</p>
          </div>
        </div>

        <div className="grid grid-cols-3 gap-3 text-center">
          <div className="rounded-xl bg-slate-950/70 border border-slate-800 px-4 py-2.5">
            <p className="text-xl font-extrabold text-amber-300 flex items-center justify-center gap-1">
              <Flame className="h-4 w-4" /> {profile.stats.total_xp}
            </p>
            <p className="text-[10px] uppercase text-slate-400">Total XP</p>
          </div>
          <div className="rounded-xl bg-slate-950/70 border border-slate-800 px-4 py-2.5">
            <p className="text-xl font-extrabold text-cyan-300">
              {profile.stats.completed_modules}/{profile.stats.total_modules}
            </p>
            <p className="text-[10px] uppercase text-slate-400">Modules</p>
          </div>
          <div className="rounded-xl bg-slate-950/70 border border-slate-800 px-4 py-2.5">
            <p className="text-xl font-extrabold text-emerald-300">
              {profile.stats.badges_earned}/{profile.stats.total_badges}
            </p>
            <p className="text-[10px] uppercase text-slate-400">Badges</p>
          </div>
        </div>
      </div>

      <div className="grid lg:grid-cols-12 gap-6">
        {/* Profile Edit Form */}
        <form onSubmit={handleSave} className="lg:col-span-5 glass-card rounded-2xl p-6 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <UserCircle className="h-5 w-5 text-cyan-400" /> Edit Profile Settings
          </h3>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1.5">Full Name</label>
            <input
              value={form.full_name}
              onChange={(e) => setForm((p) => ({ ...p, full_name: e.target.value }))}
              className="cyber-input"
              required
            />
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1.5">Experience Level</label>
            <select
              value={form.experience_level}
              onChange={(e) => setForm((p) => ({ ...p, experience_level: e.target.value }))}
              className="cyber-input"
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1.5">Bio</label>
            <textarea
              rows={3}
              maxLength={260}
              value={form.bio}
              onChange={(e) => setForm((p) => ({ ...p, bio: e.target.value }))}
              placeholder="Share your cybersecurity learning goals..."
              className="cyber-input resize-none"
            />
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-2">Avatar Accent Color</label>
            <div className="flex items-center gap-2.5">
              {COLORS.map((c) => (
                <button
                  key={c}
                  type="button"
                  onClick={() => setForm((p) => ({ ...p, avatar_color: c }))}
                  className={`h-8 w-8 rounded-lg border-2 transition ${
                    form.avatar_color === c ? 'border-white scale-110' : 'border-transparent opacity-70 hover:opacity-100'
                  }`}
                  style={{ backgroundColor: c }}
                />
              ))}
            </div>
          </div>
          <button type="submit" disabled={saving} className="btn-primary w-full">
            <Save className="h-4 w-4" /> {saving ? 'Saving...' : 'Save Changes'}
          </button>
        </form>

        {/* Completed Modules & Quiz History */}
        <div className="lg:col-span-7 space-y-5">
          <div className="glass-card rounded-2xl p-6">
            <h3 className="text-base font-bold text-white mb-3">Quiz Attempt History</h3>
            {profile.quiz_history.length === 0 ? (
              <p className="text-sm text-slate-400">No quizzes attempted yet.</p>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs">
                  <thead className="text-slate-400 uppercase text-[10px] border-b border-slate-800">
                    <tr>
                      <th className="py-2 pr-3">Level</th>
                      <th className="py-2 pr-3">Score</th>
                      <th className="py-2 pr-3">Correct</th>
                      <th className="py-2">Date</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/70">
                    {profile.quiz_history.map((q) => (
                      <tr key={q.id}>
                        <td className="py-2.5 pr-3 capitalize text-white font-medium">{q.level}</td>
                        <td className={`py-2.5 pr-3 font-bold ${q.score_percent >= 70 ? 'text-emerald-300' : 'text-amber-300'}`}>
                          {q.score_percent}%
                        </td>
                        <td className="py-2.5 pr-3 text-slate-300">{q.correct_answers}/{q.total_questions}</td>
                        <td className="py-2.5 text-slate-400">
                          {new Date(q.created_at.replace(' ', 'T') + 'Z').toLocaleDateString()}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          <div className="glass-card rounded-2xl p-6">
            <h3 className="text-base font-bold text-white mb-3">Completed Modules</h3>
            {profile.completed_modules.length === 0 ? (
              <p className="text-sm text-slate-400">Complete a virtual lab to see it tracked here.</p>
            ) : (
              <div className="grid sm:grid-cols-2 gap-2.5">
                {profile.completed_modules.map((m) => (
                  <div key={m.slug} className="rounded-xl bg-slate-950/70 border border-emerald-500/20 p-3 flex items-center gap-2.5">
                    <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
                    <div className="min-w-0">
                      <p className="text-xs font-bold text-white truncate">{m.title}</p>
                      <p className="text-[10px] text-slate-400">
                        {m.best_score !== null ? `Best: ${Math.round(m.best_score)}%` : 'Completed'} • {m.attempts} run(s)
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Achievements & Badges */}
      <div className="space-y-3">
        <h3 className="text-base font-bold text-white flex items-center gap-2 px-1">
          <Award className="h-5 w-5 text-amber-400" /> Achievements & Badges
        </h3>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-3.5">
          {profile.badges.map((b) => (
            <BadgeCard key={b.code} badge={b} />
          ))}
        </div>
      </div>
    </div>
  );
}
