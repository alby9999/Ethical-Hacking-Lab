import React, { useEffect, useState } from 'react';
import {
  BookOpen,
  CheckCircle2,
  Clock,
  Search,
  ShieldCheck,
  Sparkles,
  Target,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';
import LoadingSpinner from '../components/LoadingSpinner';

export default function LearningCenterPage() {
  const { notify, notifyBadges } = useToast();
  const [topics, setTopics] = useState([]);
  const [activeSlug, setActiveSlug] = useState('');
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    apiRequest('/api/learning-center')
      .then((d) => {
        const list = d.topics || [];
        setTopics(list);
        if (list.length) setActiveSlug(list[0].slug);
      })
      .catch((err) => notify(err.message, 'error'))
      .finally(() => setLoading(false));
  }, [notify]);

  if (loading) return <LoadingSpinner label="Loading cybersecurity curriculum..." />;

  const filtered = topics.filter(
    (t) =>
      t.title.toLowerCase().includes(search.toLowerCase()) ||
      t.category.toLowerCase().includes(search.toLowerCase())
  );
  const active = topics.find((t) => t.slug === activeSlug) || filtered[0];
  const completedCount = topics.filter((t) => t.completed).length;

  const markComplete = async (slug) => {
    setSaving(true);
    try {
      const data = await apiRequest(`/api/learning-center/${slug}/complete`, { method: 'POST' });
      setTopics((prev) => prev.map((t) => (t.slug === slug ? { ...t, completed: true } : t)));
      notify('Lesson marked complete (+25 XP)!', 'success');
      if (data.new_badges?.length) notifyBadges(data.new_badges);
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="glass-card rounded-3xl p-6 border-cyan-500/25 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-cyan-500/15 text-cyan-300 border border-cyan-500/30 mb-2">
            Module 8 • Core Curriculum
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <BookOpen className="h-7 w-7 text-cyan-400" /> Cybersecurity Learning Center
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Structured lessons with plain-language explanations, practical examples, core terminology, prevention steps, and learning objectives.
          </p>
        </div>

        <div className="rounded-2xl bg-slate-950/70 border border-slate-800 px-5 py-3 text-center shrink-0">
          <p className="text-[10px] uppercase tracking-wider text-slate-400">Progress</p>
          <p className="text-2xl font-extrabold text-emerald-300">
            {completedCount}/{topics.length}
          </p>
        </div>
      </div>

      <div className="grid lg:grid-cols-12 gap-5 items-start">
        {/* Sidebar Topic List */}
        <div className="lg:col-span-4 glass-card rounded-2xl p-4 space-y-3 lg:sticky lg:top-20">
          <div className="relative">
            <Search className="h-4 w-4 text-slate-500 absolute left-3 top-2.5" />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search 11 topics..."
              className="cyber-input pl-9 py-2 text-xs"
            />
          </div>
          <div className="max-h-[540px] overflow-y-auto space-y-1.5 pr-1">
            {filtered.map((t) => (
              <button
                key={t.slug}
                type="button"
                onClick={() => setActiveSlug(t.slug)}
                className={`w-full text-left rounded-xl p-3 border transition flex items-start justify-between gap-2 ${
                  active?.slug === t.slug
                    ? 'bg-cyan-500/15 border-cyan-500/45 text-white'
                    : 'bg-slate-950/50 border-slate-800/70 text-slate-300 hover:border-slate-700'
                }`}
              >
                <div className="min-w-0">
                  <p className="text-xs font-bold leading-snug">{t.title}</p>
                  <p className="text-[10px] text-slate-400 mt-0.5 capitalize">
                    {t.category} • {t.difficulty} • {t.read_minutes}m
                  </p>
                </div>
                {t.completed && <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />}
              </button>
            ))}
          </div>
        </div>

        {/* Active Topic Reader */}
        {active && (
          <article className="lg:col-span-8 glass-card rounded-3xl p-6 sm:p-8 space-y-6 animate-fade-up">
            <div className="flex flex-wrap items-start justify-between gap-4 border-b border-slate-800 pb-5">
              <div>
                <div className="flex items-center gap-2 flex-wrap mb-2">
                  <span className="badge-pill bg-cyan-500/15 text-cyan-300 border border-cyan-500/25">{active.category}</span>
                  <span className="badge-pill bg-slate-800 text-slate-300 capitalize">{active.difficulty}</span>
                  <span className="text-xs text-slate-400 flex items-center gap-1">
                    <Clock className="h-3.5 w-3.5" /> {active.read_minutes} min read
                  </span>
                </div>
                <h2 className="text-2xl font-extrabold text-white">{active.title}</h2>
                <p className="text-sm text-cyan-200/90 mt-1.5">{active.summary}</p>
              </div>

              <button
                onClick={() => markComplete(active.slug)}
                disabled={active.completed || saving}
                className={
                  active.completed
                    ? 'btn-secondary border-emerald-500/40 text-emerald-300 shrink-0'
                    : 'btn-primary shrink-0'
                }
              >
                <CheckCircle2 className="h-4 w-4" />
                {active.completed ? 'Completed' : saving ? 'Saving...' : 'Mark Complete'}
              </button>
            </div>

            <section className="space-y-2">
              <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300">Core Explanation</h3>
              <p className="text-sm sm:text-[15px] text-slate-200 leading-relaxed">{active.explanation}</p>
            </section>

            <section className="rounded-2xl bg-violet-500/10 border border-violet-500/25 p-5 space-y-2">
              <h3 className="text-sm font-bold text-violet-300 flex items-center gap-2">
                <Sparkles className="h-4 w-4" /> Realistic Educational Example: {active.example.title}
              </h3>
              <p className="text-sm text-slate-200"><strong>Scenario:</strong> {active.example.scenario}</p>
              <p className="text-sm text-emerald-200"><strong>Outcome:</strong> {active.example.outcome}</p>
            </section>

            <section className="space-y-3">
              <h3 className="text-sm font-bold uppercase tracking-wider text-cyan-300">Important Terminology</h3>
              <div className="grid sm:grid-cols-3 gap-3">
                {active.terminology.map((term) => (
                  <div key={term.term} className="rounded-xl bg-slate-950/75 border border-slate-800 p-3.5">
                    <p className="text-xs font-bold text-white">{term.term}</p>
                    <p className="text-xs text-slate-400 mt-1 leading-relaxed">{term.definition}</p>
                  </div>
                ))}
              </div>
            </section>

            <div className="grid sm:grid-cols-2 gap-4">
              <section className="rounded-2xl bg-emerald-500/5 border border-emerald-500/25 p-5 space-y-2.5">
                <h3 className="text-sm font-bold text-emerald-300 flex items-center gap-2">
                  <ShieldCheck className="h-4 w-4" /> Prevention Techniques
                </h3>
                <ul className="space-y-2 text-xs text-slate-200">
                  {active.prevention.map((p, i) => (
                    <li key={i} className="flex items-start gap-2">
                      <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400 shrink-0 mt-0.5" />
                      <span>{p}</span>
                    </li>
                  ))}
                </ul>
              </section>

              <section className="rounded-2xl bg-blue-500/5 border border-blue-500/25 p-5 space-y-2.5">
                <h3 className="text-sm font-bold text-blue-300 flex items-center gap-2">
                  <Target className="h-4 w-4" /> Learning Objectives
                </h3>
                <ul className="space-y-2 text-xs text-slate-200 list-disc list-inside">
                  {active.objectives.map((o, i) => (
                    <li key={i}>{o}</li>
                  ))}
                </ul>
              </section>
            </div>
          </article>
        )}
      </div>
    </div>
  );
}
