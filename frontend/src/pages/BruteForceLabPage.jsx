import React, { useEffect, useMemo, useRef, useState } from 'react';
import '../lib/chartSetup';
import { Line } from 'react-chartjs-2';
import {
  AlertTriangle,
  CheckCircle2,
  Eye,
  EyeOff,
  KeyRound,
  Lock,
  Play,
  RotateCcw,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  XCircle,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';

const QUICK_EXAMPLES = [
  { label: 'PIN: 4821', value: '4821', tag: 'Found fast', color: 'rose' },
  { label: 'Word: summer2026', value: 'summer2026', tag: 'In dictionary', color: 'rose' },
  { label: 'Pattern: Cat123', value: 'Cat123', tag: 'Rule trick', color: 'amber' },
  { label: 'Letters: cat', value: 'cat', tag: 'Short letters', color: 'amber' },
  { label: 'Strong: Cedar-Orbit-83!', value: 'Cedar-Orbit-83!', tag: 'Protected', color: 'emerald' },
];

export default function BruteForceLabPage() {
  const { notifyBadges } = useToast();
  const [samplePassword, setSamplePassword] = useState('4821');
  const [showPassword, setShowPassword] = useState(true);
  const [attackMethod, setAttackMethod] = useState('auto');

  const [running, setRunning] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState(null);
  const [visibleAttempts, setVisibleAttempts] = useState([]);
  const [currentGuess, setCurrentGuess] = useState('');
  const [progress, setProgress] = useState(0);
  const timerRef = useRef(null);

  useEffect(() => {
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, []);

  // Simple live checklist so users immediately see what makes a password stronger
  const checks = useMemo(() => {
    const p = samplePassword || '';
    return [
      { label: '12+ characters', ok: p.length >= 12 },
      { label: 'Uppercase (A–Z)', ok: /[A-Z]/.test(p) },
      { label: 'Lowercase (a–z)', ok: /[a-z]/.test(p) },
      { label: 'Number (0–9)', ok: /\d/.test(p) },
      { label: 'Symbol (!@#$-)', ok: /[^A-Za-z0-9]/.test(p) },
    ];
  }, [samplePassword]);

  const handleRun = async (e, overridePwd = null) => {
    if (e) e.preventDefault();
    const pwdToTest = overridePwd !== null ? overridePwd : samplePassword;
    if (!pwdToTest.trim()) {
      setError('Type a fake sample password first (never use a real password).');
      return;
    }
    if (timerRef.current) clearInterval(timerRef.current);

    setError('');
    setRunning(true);
    setVisibleAttempts([]);
    setCurrentGuess('');
    setProgress(0);
    setResult(null);

    try {
      const data = await apiRequest('/api/sim/brute-force/run', {
        method: 'POST',
        body: {
          sample_password: pwdToTest,
          mode: 'auto',
          attack_method: attackMethod,
        },
      });

      const list = data.simulated_attempts || [];
      let index = 0;

      timerRef.current = setInterval(() => {
        index += 1;
        const frame = list[index - 1];
        if (frame) setCurrentGuess(frame.candidate);
        setVisibleAttempts(list.slice(0, index));
        setProgress(Math.round((index / Math.max(list.length, 1)) * 100));

        if (index >= list.length) {
          clearInterval(timerRef.current);
          setResult(data);
          setRunning(false);
          if (data.new_badges?.length) notifyBadges(data.new_badges);
        }
      }, 95);
    } catch (err) {
      setError(err.message);
      setRunning(false);
    }
  };

  const resetLab = () => {
    if (timerRef.current) clearInterval(timerRef.current);
    setRunning(false);
    setResult(null);
    setVisibleAttempts([]);
    setCurrentGuess('');
    setProgress(0);
    setError('');
  };

  const runQuickExample = (val) => {
    setSamplePassword(val);
    handleRun(null, val);
  };

  const curveData = result
    ? {
        labels: result.comparison_curve.map((c) => c.length),
        datasets: [
          {
            label: 'Time scale (log10 seconds)',
            data: result.comparison_curve.map((c) => c.log10_seconds),
            borderColor: '#06b6d4',
            backgroundColor: 'rgba(6, 182, 212, 0.16)',
            fill: true,
            tension: 0.35,
            pointBackgroundColor: '#8b5cf6',
            pointRadius: 5,
          },
        ],
      }
    : null;

  const badgeClass = (color) => {
    if (color === 'rose') return 'bg-rose-500/10 border-rose-500/30 text-rose-200 hover:bg-rose-500/20';
    if (color === 'amber') return 'bg-amber-500/10 border-amber-500/30 text-amber-200 hover:bg-amber-500/20';
    return 'bg-emerald-500/10 border-emerald-500/30 text-emerald-200 hover:bg-emerald-500/20';
  };

  return (
    <div className="space-y-6">
      {/* Simple, Clear Header */}
      <div className="glass-card rounded-3xl p-6 border-cyan-500/30 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-cyan-500/15 text-cyan-300 border border-cyan-500/30 mb-2">
            Module 2 • Interactive Password Simulator
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <KeyRound className="h-7 w-7 text-cyan-400" /> Brute-Force Attack Simulator
          </h1>
          <p className="text-sm text-slate-300 mt-1.5 max-w-2xl">
            Type any <strong className="text-amber-300">fake</strong> password below (or click an example) to watch how a computer guesses weak passwords immediately — and why strong passphrases stop it cold.
          </p>
        </div>
        <div className="rounded-xl bg-emerald-500/10 border border-emerald-500/25 px-4 py-2.5 text-xs text-emerald-200 max-w-xs flex items-center gap-2">
          <Lock className="h-4 w-4 shrink-0" />
          100% local & safe. Never type your real password.
        </div>
      </div>

      {/* Main 2-Column Simulator */}
      <div className="grid lg:grid-cols-12 gap-6">
        {/* Left: Simple 3-Step Controls */}
        <form onSubmit={handleRun} className="lg:col-span-5 glass-card rounded-2xl p-6 space-y-5">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-wider text-cyan-400 mb-1">Step 1 • Enter a Fake Password</p>
            <div className="relative">
              <input
                type={showPassword ? 'text' : 'password'}
                value={samplePassword}
                onChange={(e) => setSamplePassword(e.target.value)}
                placeholder="Try 4821, cat, Cat123, or Cedar-Orbit-83!"
                maxLength={64}
                className="cyber-input pr-11 font-mono text-base"
              />
              <button
                type="button"
                onClick={() => setShowPassword((s) => !s)}
                className="absolute right-3 top-3 text-slate-400 hover:text-cyan-300"
                aria-label="Toggle visibility"
              >
                {showPassword ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
              </button>
            </div>

            {/* Live checklist */}
            <div className="flex flex-wrap gap-1.5 mt-3">
              {checks.map((c) => (
                <span
                  key={c.label}
                  className={`inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-[11px] border ${
                    c.ok
                      ? 'bg-emerald-500/15 border-emerald-500/35 text-emerald-200'
                      : 'bg-slate-900/70 border-slate-700 text-slate-500'
                  }`}
                >
                  {c.ok ? <CheckCircle2 className="h-3 w-3" /> : <XCircle className="h-3 w-3" />}
                  {c.label}
                </span>
              ))}
            </div>
          </div>

          {/* One-Click Test Buttons */}
          <div>
            <p className="text-[11px] font-bold uppercase tracking-wider text-slate-400 mb-2">Or Click a Quick Example to Test Live</p>
            <div className="flex flex-wrap gap-2">
              {QUICK_EXAMPLES.map((ex) => (
                <button
                  key={ex.value}
                  type="button"
                  disabled={running}
                  onClick={() => runQuickExample(ex.value)}
                  className={`rounded-xl border px-3 py-1.5 text-xs font-semibold transition ${badgeClass(ex.color)}`}
                >
                  {ex.label}
                </button>
              ))}
            </div>
          </div>

          {/* Step 2: Simple Method Choice */}
          <div>
            <p className="text-[11px] font-bold uppercase tracking-wider text-cyan-400 mb-1.5">Step 2 • Guessing Strategy</p>
            <select
              value={attackMethod}
              onChange={(e) => setAttackMethod(e.target.value)}
              className="cyber-input"
            >
              <option value="auto">Smart Demo (Words, Rules & Short PINs)</option>
              <option value="dictionary">Dictionary List + Simple Tricks (word123, Word!)</option>
              <option value="exhaustive">Count Every Combination (1–4 digit PINs / 1–3 letters)</option>
            </select>
          </div>

          {error && (
            <div className="rounded-xl border border-rose-500/40 bg-rose-500/10 px-3.5 py-2.5 text-xs text-rose-200 flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 shrink-0" /> {error}
            </div>
          )}

          {/* Step 3: Action */}
          <div className="flex gap-2.5">
            <button type="submit" disabled={running} className="btn-primary flex-1 py-3 text-sm">
              <Play className="h-4 w-4" /> {running ? 'Guessing...' : 'Step 3 • Try to Guess Password'}
            </button>
            <button type="button" onClick={resetLab} className="btn-secondary px-3.5" aria-label="Reset">
              <RotateCcw className="h-4 w-4" />
            </button>
          </div>

          <p className="text-[11px] text-slate-500 leading-relaxed">
            This safe simulator can find: <strong>1–4 digit PINs</strong> (e.g. <code>4821</code>), <strong>1–3 lowercase letters</strong> (e.g. <code>cat</code>), and <strong>hundreds of everyday simple words + common endings</strong> (e.g. <code>banana</code>, <code>Ocean123</code>, <code>laptop!</code>, <code>summer2026</code>). Strong unpredictable passwords stop it safely and show why using math!
          </p>
        </form>

        {/* Right: Big Visual Guessing Display */}
        <div className="lg:col-span-7 glass-card rounded-2xl p-6 flex flex-col justify-between gap-4">
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-white">Live Password Guessing Screen</h3>
              <span className="text-xs font-mono text-cyan-300">
                Progress: {progress}%
              </span>
            </div>

            {/* Big Readable Current Guess Box */}
            <div
              className={`rounded-2xl border p-6 text-center transition-all ${
                result?.matched_in_demo_list
                  ? 'bg-rose-500/15 border-rose-400/60 shadow-[0_0_28px_-8px_rgba(244,63,94,0.5)]'
                  : result && !result.matched_in_demo_list
                  ? 'bg-emerald-500/15 border-emerald-400/60 shadow-[0_0_28px_-8px_rgba(16,185,129,0.45)]'
                  : 'bg-slate-950/90 border-slate-800'
              }`}
            >
              <p className="text-[11px] uppercase tracking-[0.18em] text-slate-400 mb-2">
                {running
                  ? 'Simulator is trying...'
                  : result?.matched_in_demo_list
                  ? 'Password Cracked!'
                  : result
                  ? 'Simulator Gave Up — Too Strong!'
                  : 'Ready to Start'}
              </p>
              <p className="font-mono text-3xl sm:text-4xl font-extrabold tracking-widest text-white min-h-[44px] break-all">
                {running
                  ? currentGuess || '...'
                  : result?.matched_in_demo_list
                  ? result.found_value
                  : result
                  ? 'PROTECTED'
                  : '••••'}
              </p>
              {result && (
                <p
                  className={`text-xs font-semibold mt-2 ${
                    result.matched_in_demo_list ? 'text-rose-200' : 'text-emerald-200'
                  }`}
                >
                  {result.attempts_display_note}
                </p>
              )}
            </div>

            {/* Progress Bar */}
            <div className="h-2.5 rounded-full bg-slate-800 overflow-hidden">
              <div
                className={`h-full transition-all duration-150 ${
                  result?.matched_in_demo_list
                    ? 'bg-gradient-to-r from-amber-400 to-rose-500'
                    : 'bg-gradient-to-r from-cyan-400 via-blue-500 to-emerald-400'
                }`}
                style={{ width: `${progress}%` }}
              />
            </div>

            {/* Compact Scrolling Guess Log */}
            <div className="max-h-[195px] overflow-y-auto rounded-xl bg-slate-950/85 border border-slate-800 p-3 font-mono text-xs space-y-1">
              {visibleAttempts.length === 0 ? (
                <p className="text-slate-500 py-6 text-center">
                  Guesses will appear here step by step once you click Start.
                </p>
              ) : (
                visibleAttempts.map((item) => {
                  const isHit = item.status.startsWith('MATCH');
                  return (
                    <div
                      key={`${item.attempt}-${item.candidate}`}
                      className={`flex items-center justify-between gap-2 px-2.5 py-1 rounded-lg ${
                        isHit ? 'bg-rose-500/25 text-rose-100 font-bold border border-rose-500/40' : 'text-slate-400'
                      }`}
                    >
                      <span>
                        Try #{item.attempt.toLocaleString()}: <span className="text-cyan-300">"{item.candidate}"</span>
                      </span>
                      <span className={isHit ? 'text-rose-300' : 'text-slate-600'}>
                        {isHit ? 'MATCH!' : item.status === 'stopped_too_strong' ? 'failed' : 'nope'}
                      </span>
                    </div>
                  );
                })
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Clear Verdict & Explanation After Simulation */}
      {result && (
        <div className="space-y-5 animate-fade-up">
          <div
            className={`glass-card rounded-2xl p-6 border flex items-start gap-4 ${
              result.matched_in_demo_list ? 'border-rose-500/45 bg-rose-500/5' : 'border-emerald-500/45 bg-emerald-500/5'
            }`}
          >
            {result.matched_in_demo_list ? (
              <ShieldAlert className="h-8 w-8 text-rose-400 shrink-0 mt-0.5" />
            ) : (
              <ShieldCheck className="h-8 w-8 text-emerald-400 shrink-0 mt-0.5" />
            )}
            <div className="space-y-1.5">
              <h2 className="text-xl font-extrabold text-white">{result.headline}</h2>
              <p className="text-sm text-slate-200 leading-relaxed">{result.explanation}</p>
            </div>
          </div>

          {/* 3 Simple Stat Cards */}
          <div className="grid sm:grid-cols-3 gap-4">
            <div className="glass-card rounded-2xl p-5">
              <p className="text-xs text-slate-400">Password Strength</p>
              <p className={`text-2xl font-extrabold mt-1 ${result.profile.strength_score >= 60 ? 'text-emerald-300' : 'text-rose-300'}`}>
                {result.profile.rating}
              </p>
              <div className="h-2 rounded-full bg-slate-800 overflow-hidden mt-2.5">
                <div
                  className={`h-full rounded-full ${
                    result.profile.strength_score >= 75
                      ? 'bg-emerald-400'
                      : result.profile.strength_score >= 45
                      ? 'bg-amber-400'
                      : 'bg-rose-500'
                  }`}
                  style={{ width: `${result.profile.strength_score}%` }}
                />
              </div>
            </div>

            <div className="glass-card rounded-2xl p-5">
              <p className="text-xs text-slate-400">Total Possible Combinations</p>
              <p className="text-xl font-extrabold text-cyan-300 mt-1 break-words">{result.profile.search_space_display}</p>
              <p className="text-[11px] text-slate-500 mt-1">
                {result.profile.length} characters • {result.profile.charset_size} character options each
              </p>
            </div>

            <div className="glass-card rounded-2xl p-5">
              <p className="text-xs text-slate-400">Real-World Guess Time (Online w/ Limit)</p>
              <p className="text-base font-bold text-amber-300 mt-1">{result.time_estimates.online_rate_limited}</p>
              <p className="text-[11px] text-slate-500 mt-1">
                Offline fast rig: {result.time_estimates.offline_fast_hash}
              </p>
            </div>
          </div>

          <div className="grid lg:grid-cols-12 gap-5">
            <div className="lg:col-span-7 glass-card rounded-2xl p-6">
              <h4 className="text-base font-bold text-white mb-1">Why Longer Passwords Win Every Time</h4>
              <p className="text-xs text-slate-400 mb-4">
                Hover over each point to see how adding just 2 characters multiplies guessing time dramatically.
              </p>
              <div className="h-56">
                <Line
                  data={curveData}
                  options={{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                      legend: { display: false },
                      tooltip: {
                        backgroundColor: '#0f172a',
                        borderColor: '#06b6d4',
                        borderWidth: 1,
                        callbacks: {
                          label: (ctx) => result.comparison_curve[ctx.dataIndex]?.label || `${ctx.raw}`,
                        },
                      },
                    },
                    scales: {
                      y: { grid: { color: 'rgba(51,65,85,0.35)' }, ticks: { color: '#94a3b8' }, title: { display: true, text: 'Time scale (log10 sec)', color: '#94a3b8' } },
                      x: { grid: { display: false }, ticks: { color: '#94a3b8' } },
                    },
                  }}
                />
              </div>
            </div>

            <div className="lg:col-span-5 glass-card rounded-2xl p-6 space-y-3">
              <h4 className="text-base font-bold text-white flex items-center gap-2">
                <Sparkles className="h-4 w-4 text-cyan-400" /> How to Make It Stronger
              </h4>
              <ul className="space-y-2.5">
                {result.profile.recommendations.map((rec, i) => (
                  <li key={i} className="flex items-start gap-2.5 text-sm text-slate-300">
                    <CheckCircle2 className="h-4 w-4 text-emerald-400 mt-0.5 shrink-0" />
                    <span>{rec}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
