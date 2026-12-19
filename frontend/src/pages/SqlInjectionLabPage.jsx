import React, { useEffect, useState } from 'react';
import {
  AlertTriangle,
  CheckCircle2,
  DatabaseZap,
  Lock,
  Play,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';

export default function SqlInjectionLabPage() {
  const { notify, notifyBadges } = useToast();
  const [payloads, setPayloads] = useState([]);
  const [username, setUsername] = useState("' OR '1'='1' --");
  const [accessCode, setAccessCode] = useState('anything');
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState(null);

  useEffect(() => {
    apiRequest('/api/sim/sqli/meta')
      .then((d) => setPayloads(d.sample_payloads || []))
      .catch(() => {});
  }, []);

  const handleRun = async (e) => {
    e?.preventDefault();
    setRunning(true);
    try {
      const data = await apiRequest('/api/sim/sqli/run', {
        method: 'POST',
        body: { username, access_code: accessCode },
      });
      setResult(data);
      if (data.new_badges?.length) notifyBadges(data.new_badges);
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setRunning(false);
    }
  };

  const applyPreset = (p) => {
    setUsername(p.username);
    setAccessCode(p.access_code);
  };

  return (
    <div className="space-y-6">
      <div className="glass-card rounded-3xl p-6 border-blue-500/30 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-blue-500/15 text-blue-300 border border-blue-500/30 mb-2">
            Module 4 • Web Application Security
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <DatabaseZap className="h-7 w-7 text-blue-400" /> SQL Injection Awareness Lab
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Watch how unsafe string concatenation lets untrusted input rewrite SQL logic — and how parameterized queries neutralize the exact same payload inside an isolated read-only fictional database.
          </p>
        </div>
        <div className="rounded-xl bg-emerald-500/10 border border-emerald-500/25 px-4 py-2.5 text-xs text-emerald-200 flex items-center gap-2 max-w-xs">
          <Lock className="h-4 w-4 shrink-0" />
          Separate read-only sandbox DB (`sqli_sandbox.db`). Real app data is completely isolated.
        </div>
      </div>

      {/* Preset Inputs & Sample Login */}
      <div className="grid lg:grid-cols-12 gap-6">
        <form onSubmit={handleRun} className="lg:col-span-5 glass-card rounded-2xl p-6 space-y-4">
          <h3 className="text-base font-bold text-white">Fictional Sandbox Login Form</h3>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1.5">Username Input</label>
            <input
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              className="cyber-input font-mono"
              placeholder="e.g., alice_demo"
            />
          </div>
          <div>
            <label className="block text-xs font-medium text-slate-300 mb-1.5">Access Code Input</label>
            <input
              value={accessCode}
              onChange={(e) => setAccessCode(e.target.value)}
              className="cyber-input font-mono"
              placeholder="e.g., LabDemo-901"
            />
          </div>
          <button type="submit" disabled={running} className="btn-primary w-full">
            <Play className="h-4 w-4" /> {running ? 'Comparing Queries...' : 'Execute Side-by-Side Comparison'}
          </button>
        </form>

        <div className="lg:col-span-7 glass-card rounded-2xl p-6">
          <h3 className="text-base font-bold text-white mb-1 flex items-center gap-2">
            <Sparkles className="h-4 w-4 text-cyan-400" /> Predefined Demonstration Inputs
          </h3>
          <p className="text-xs text-slate-400 mb-4">Click any scenario to load it into the fictional login form.</p>
          <div className="grid sm:grid-cols-2 gap-3">
            {payloads.map((p) => (
              <button
                key={p.label}
                type="button"
                onClick={() => applyPreset(p)}
                className="text-left rounded-xl border border-slate-800 bg-slate-950/70 p-3.5 hover:border-cyan-500/45 transition"
              >
                <p className="text-xs font-bold text-cyan-300">{p.label}</p>
                <p className="text-[11px] font-mono text-white mt-1 truncate">user: {p.username}</p>
                <p className="text-[11px] text-slate-400 mt-1 leading-snug">{p.note}</p>
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Results Side-by-Side */}
      {result && (
        <div className="space-y-5 animate-fade-up">
          <div
            className={`glass-card rounded-2xl p-5 border flex items-start gap-3 ${
              result.bypass_detected ? 'border-rose-500/40 bg-rose-500/5' : 'border-cyan-500/35 bg-cyan-500/5'
            }`}
          >
            {result.bypass_detected ? (
              <AlertTriangle className="h-6 w-6 text-rose-400 shrink-0 mt-0.5" />
            ) : (
              <CheckCircle2 className="h-6 w-6 text-cyan-400 shrink-0 mt-0.5" />
            )}
            <p className="text-sm text-slate-200 leading-relaxed">{result.summary}</p>
          </div>

          <div className="grid lg:grid-cols-2 gap-5">
            {/* Vulnerable Column */}
            <div className="glass-card rounded-2xl p-6 border-rose-500/35 space-y-4">
              <div className="flex items-center justify-between gap-2">
                <h3 className="text-base font-bold text-rose-300 flex items-center gap-2">
                  <ShieldAlert className="h-5 w-5" /> Insecure Concatenated Query
                </h3>
                <span
                  className={`badge-pill ${
                    result.vulnerable.access_granted
                      ? 'bg-rose-500/20 text-rose-200 border border-rose-500/40'
                      : 'bg-slate-800 text-slate-300'
                  }`}
                >
                  {result.vulnerable.access_granted ? `EXPOSED ${result.vulnerable.row_count} ROW(S)` : '0 Rows'}
                </span>
              </div>
              <pre className="rounded-xl bg-slate-950 border border-rose-500/25 p-4 text-xs font-mono text-rose-200 overflow-x-auto whitespace-pre-wrap">
                {result.vulnerable.query_preview}
              </pre>
              {result.vulnerable.error ? (
                <div className="rounded-xl bg-rose-500/15 border border-rose-500/30 p-3 text-xs text-rose-200 font-mono">
                  {result.vulnerable.error}
                </div>
              ) : result.vulnerable.rows.length > 0 ? (
                <div className="space-y-2">
                  {result.vulnerable.rows.map((row) => (
                    <div key={row.id} className="rounded-xl bg-slate-950/80 border border-slate-800 p-3 text-xs">
                      <div className="flex items-center justify-between">
                        <span className="font-bold text-white">{row.full_name}</span>
                        <span className="font-mono text-amber-300">{row.role}</span>
                      </div>
                      <p className="text-slate-400 mt-0.5">@{row.username} • {row.department}</p>
                      <p className="text-rose-200/90 mt-1">{row.fake_note}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-slate-400">No fictional records returned.</p>
              )}
            </div>

            {/* Parameterized Safe Column */}
            <div className="glass-card rounded-2xl p-6 border-emerald-500/35 space-y-4">
              <div className="flex items-center justify-between gap-2">
                <h3 className="text-base font-bold text-emerald-300 flex items-center gap-2">
                  <ShieldCheck className="h-5 w-5" /> Parameterized Safe Query
                </h3>
                <span
                  className={`badge-pill ${
                    result.parameterized.access_granted
                      ? 'bg-emerald-500/20 text-emerald-200 border border-emerald-500/40'
                      : 'bg-cyan-500/15 text-cyan-200 border border-cyan-500/30'
                  }`}
                >
                  {result.parameterized.access_granted ? 'VALID LOGIN (1 ROW)' : 'BLOCKED (0 ROWS)'}
                </span>
              </div>
              <pre className="rounded-xl bg-slate-950 border border-emerald-500/25 p-4 text-xs font-mono text-emerald-200 overflow-x-auto whitespace-pre-wrap">
                {result.parameterized.query_preview}
                {'\n\n'}-- Bound Parameters (treated strictly as literal data):
                {'\n'}[0] = {JSON.stringify(result.parameterized.bound_params[0])}
                {'\n'}[1] = {JSON.stringify(result.parameterized.bound_params[1])}
              </pre>
              {result.parameterized.rows.length > 0 ? (
                <div className="space-y-2">
                  {result.parameterized.rows.map((row) => (
                    <div key={row.id} className="rounded-xl bg-slate-950/80 border border-emerald-500/30 p-3 text-xs">
                      <div className="flex items-center justify-between">
                        <span className="font-bold text-white">{row.full_name}</span>
                        <span className="font-mono text-emerald-300">{row.role}</span>
                      </div>
                      <p className="text-slate-400 mt-0.5">@{row.username} • {row.department}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="rounded-xl bg-emerald-500/10 border border-emerald-500/25 p-3.5 text-xs text-emerald-200">
                  Access Denied Safely — injection syntax was neutralized as plain text.
                </div>
              )}
            </div>
          </div>

          <div className="glass-card rounded-2xl p-5">
            <h4 className="text-sm font-bold text-white mb-3">How Developers Prevent SQL Injection</h4>
            <div className="grid sm:grid-cols-2 gap-2.5">
              {result.defense_tips.map((tip, i) => (
                <div key={i} className="flex items-start gap-2 text-xs text-slate-300">
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                  <span>{tip}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
