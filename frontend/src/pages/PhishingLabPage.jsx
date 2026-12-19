import React, { useEffect, useState } from 'react';
import {
  AlertTriangle,
  CheckCircle2,
  Link2,
  Mail,
  MailWarning,
  Paperclip,
  RotateCcw,
  ShieldCheck,
  XCircle,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';
import LoadingSpinner from '../components/LoadingSpinner';

export default function PhishingLabPage() {
  const { notify, notifyBadges } = useToast();
  const [scenarios, setScenarios] = useState([]);
  const [activeIdx, setActiveIdx] = useState(0);
  const [answers, setAnswers] = useState({});
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    apiRequest('/api/sim/phishing/scenarios')
      .then((d) => setScenarios(d.scenarios || []))
      .catch((err) => notify(err.message, 'error'))
      .finally(() => setLoading(false));
  }, [notify]);

  if (loading) return <LoadingSpinner label="Loading fictional phishing inbox..." />;

  const active = scenarios[activeIdx];
  const answeredCount = Object.keys(answers).length;
  const activeResult = report?.results?.find((r) => r.id === active?.id);

  const classify = (scenarioId, isPhishing) => {
    if (report) return;
    setAnswers((prev) => ({ ...prev, [scenarioId]: isPhishing }));
    if (activeIdx < scenarios.length - 1) {
      setTimeout(() => setActiveIdx((i) => Math.min(i + 1, scenarios.length - 1)), 180);
    }
  };

  const handleSubmit = async () => {
    if (answeredCount < scenarios.length) {
      notify(`Please classify all ${scenarios.length} emails (${answeredCount} done).`, 'info');
      return;
    }
    setSubmitting(true);
    try {
      const data = await apiRequest('/api/sim/phishing/submit', {
        method: 'POST',
        body: { answers },
      });
      setReport(data);
      notify(`Phishing Awareness Score: ${data.score_percent}% (${data.correct}/${data.total})`, 'success');
      if (data.new_badges?.length) notifyBadges(data.new_badges);
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setSubmitting(false);
    }
  };

  const resetLab = () => {
    setAnswers({});
    setReport(null);
    setActiveIdx(0);
  };

  const redFlagBadgeColor = (type) => {
    if (type === 'sender') return 'bg-rose-500/15 text-rose-300 border-rose-500/35';
    if (type === 'url') return 'bg-amber-500/15 text-amber-300 border-amber-500/35';
    if (type === 'attachment') return 'bg-violet-500/15 text-violet-300 border-violet-500/35';
    return 'bg-cyan-500/15 text-cyan-300 border-cyan-500/35';
  };

  return (
    <div className="space-y-6">
      <div className="glass-card rounded-3xl p-6 border-violet-500/30 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-violet-500/15 text-violet-300 border border-violet-500/30 mb-2">
            Module 3 • Social Engineering Training
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <MailWarning className="h-7 w-7 text-violet-400" /> Phishing Awareness Lab
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Inspect {scenarios.length} fictional emails. Spot suspicious sender domains, lookalike URLs, urgent threats, and dangerous attachments — links are disabled and never open externally.
          </p>
        </div>

        <div className="flex items-center gap-3 shrink-0">
          {report ? (
            <div className="rounded-2xl bg-emerald-500/10 border border-emerald-500/30 px-4 py-2.5 text-center">
              <p className="text-[10px] uppercase tracking-wider text-emerald-300">Final Score</p>
              <p className="text-2xl font-extrabold text-white">{report.score_percent}%</p>
            </div>
          ) : (
            <div className="rounded-2xl bg-slate-950/70 border border-slate-800 px-4 py-2.5 text-center">
              <p className="text-[10px] uppercase tracking-wider text-slate-400">Classified</p>
              <p className="text-xl font-extrabold text-cyan-300">{answeredCount}/{scenarios.length}</p>
            </div>
          )}
          {report ? (
            <button onClick={resetLab} className="btn-secondary">
              <RotateCcw className="h-4 w-4" /> Retry Inbox
            </button>
          ) : (
            <button
              onClick={handleSubmit}
              disabled={submitting || answeredCount < scenarios.length}
              className="btn-primary"
            >
              {submitting ? 'Grading...' : 'Submit & Grade'}
            </button>
          )}
        </div>
      </div>

      {/* Main Split Inbox */}
      <div className="grid lg:grid-cols-12 gap-5">
        {/* Email List Sidebar */}
        <div className="lg:col-span-4 glass-card rounded-2xl p-3 max-h-[640px] overflow-y-auto space-y-1.5">
          {scenarios.map((s, idx) => {
            const chosen = answers[s.id];
            const res = report?.results?.find((r) => r.id === s.id);
            const isActive = idx === activeIdx;
            return (
              <button
                key={s.id}
                type="button"
                onClick={() => setActiveIdx(idx)}
                className={`w-full text-left rounded-xl p-3 border transition ${
                  isActive
                    ? 'bg-cyan-500/15 border-cyan-500/45'
                    : 'bg-slate-950/50 border-slate-800/70 hover:border-slate-700'
                }`}
              >
                <div className="flex items-center justify-between gap-2">
                  <span className="text-xs font-semibold text-white truncate">{s.sender_name}</span>
                  {res ? (
                    res.is_correct ? (
                      <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
                    ) : (
                      <XCircle className="h-4 w-4 text-rose-400 shrink-0" />
                    )
                  ) : chosen !== undefined ? (
                    <span
                      className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                        chosen ? 'bg-rose-500/20 text-rose-300' : 'bg-emerald-500/20 text-emerald-300'
                      }`}
                    >
                      {chosen ? 'Phish' : 'Safe'}
                    </span>
                  ) : (
                    <span className="text-[10px] text-slate-500 capitalize">{s.difficulty}</span>
                  )}
                </div>
                <p className="text-xs text-slate-400 truncate mt-1">{s.subject}</p>
              </button>
            );
          })}
        </div>

        {/* Email Inspector */}
        {active && (
          <div className="lg:col-span-8 glass-card rounded-2xl p-6 flex flex-col justify-between gap-5">
            <div className="space-y-4">
              <div className="flex items-start justify-between gap-4 border-b border-slate-800 pb-4">
                <div>
                  <span className="badge-pill bg-slate-800 text-slate-300 capitalize mb-2">
                    Scenario #{active.id} • {active.difficulty}
                  </span>
                  <h2 className="text-lg sm:text-xl font-bold text-white">{active.subject}</h2>
                  <div className="mt-2 flex flex-wrap items-center gap-2 text-xs">
                    <span className="text-slate-400">From:</span>
                    <span className="font-semibold text-white">{active.sender_name}</span>
                    <span
                      className={`font-mono px-2 py-0.5 rounded-md border ${
                        activeResult?.red_flags?.some((f) => f.type === 'sender')
                          ? 'bg-rose-500/15 text-rose-300 border-rose-500/40'
                          : 'bg-slate-900 text-cyan-300 border-slate-700'
                      }`}
                    >
                      &lt;{active.sender_email}&gt;
                    </span>
                  </div>
                </div>
                <span className="text-xs text-slate-500 shrink-0">{active.date}</span>
              </div>

              {/* Body */}
              <div className="rounded-xl bg-slate-950/75 border border-slate-800 p-5 text-sm text-slate-200 whitespace-pre-line leading-relaxed">
                {active.body}
              </div>

              {/* URL Preview (non-clickable safe display) */}
              {active.url_preview && (
                <div className="rounded-xl border border-amber-500/30 bg-amber-500/5 px-4 py-3 flex items-start gap-2.5">
                  <Link2 className="h-4 w-4 text-amber-400 mt-0.5 shrink-0" />
                  <div className="min-w-0">
                    <p className="text-[11px] font-bold uppercase tracking-wider text-amber-300">
                      Link Preview (Disabled for Safety)
                    </p>
                    <p className="text-xs font-mono text-amber-100 break-all mt-0.5">{active.url_preview}</p>
                  </div>
                </div>
              )}

              {/* Attachment Preview */}
              {active.attachment && (
                <div className="rounded-xl border border-violet-500/30 bg-violet-500/5 px-4 py-3 flex items-center gap-2.5">
                  <Paperclip className="h-4 w-4 text-violet-400 shrink-0" />
                  <div>
                    <p className="text-[11px] font-bold uppercase tracking-wider text-violet-300">Attachment (Non-Executable Preview)</p>
                    <p className="text-xs font-mono text-white">{active.attachment}</p>
                  </div>
                </div>
              )}

              {/* Explanation Panel After Grading */}
              {activeResult && (
                <div
                  className={`rounded-2xl p-5 border space-y-3 animate-fade-up ${
                    activeResult.is_correct
                      ? 'border-emerald-500/40 bg-emerald-500/10'
                      : 'border-rose-500/40 bg-rose-500/10'
                  }`}
                >
                  <div className="flex items-center gap-2">
                    {activeResult.is_correct ? (
                      <CheckCircle2 className="h-5 w-5 text-emerald-400" />
                    ) : (
                      <XCircle className="h-5 w-5 text-rose-400" />
                    )}
                    <h4 className="font-bold text-white text-sm">
                      {activeResult.is_correct ? 'Correct Assessment!' : 'Missed This One'} — Actually:{' '}
                      <span className={activeResult.actual_is_phishing ? 'text-rose-300' : 'text-emerald-300'}>
                        {activeResult.actual_is_phishing ? 'PHISHING' : 'LEGITIMATE'}
                      </span>
                    </h4>
                  </div>
                  <p className="text-sm text-slate-200 leading-relaxed">{activeResult.explanation}</p>
                  {activeResult.red_flags?.length > 0 && (
                    <div className="space-y-2 pt-1">
                      <p className="text-[11px] font-bold uppercase tracking-wider text-slate-300">Highlighted Indicators</p>
                      <div className="flex flex-col gap-1.5">
                        {activeResult.red_flags.map((rf, i) => (
                          <div key={i} className={`rounded-lg border px-3 py-2 text-xs ${redFlagBadgeColor(rf.type)}`}>
                            <strong className="uppercase mr-1.5">[{rf.type}]</strong> {rf.detail}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>

            {/* Action Buttons */}
            {!report && (
              <div className="flex flex-col sm:flex-row gap-3 pt-2 border-t border-slate-800">
                <button
                  type="button"
                  onClick={() => classify(active.id, true)}
                  className={`flex-1 inline-flex items-center justify-center gap-2 rounded-xl px-4 py-3 text-sm font-bold border transition ${
                    answers[active.id] === true
                      ? 'bg-rose-500/25 border-rose-400 text-white'
                      : 'bg-rose-500/10 border-rose-500/35 text-rose-200 hover:bg-rose-500/20'
                  }`}
                >
                  <AlertTriangle className="h-4 w-4" /> Mark as Phishing
                </button>
                <button
                  type="button"
                  onClick={() => classify(active.id, false)}
                  className={`flex-1 inline-flex items-center justify-center gap-2 rounded-xl px-4 py-3 text-sm font-bold border transition ${
                    answers[active.id] === false
                      ? 'bg-emerald-500/25 border-emerald-400 text-white'
                      : 'bg-emerald-500/10 border-emerald-500/35 text-emerald-200 hover:bg-emerald-500/20'
                  }`}
                >
                  <ShieldCheck className="h-4 w-4" /> Mark as Legitimate
                </button>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Bottom Summary Note */}
      <div className="rounded-xl bg-slate-950/60 border border-slate-800 px-4 py-3 text-xs text-slate-400 flex items-center gap-2">
        <Mail className="h-4 w-4 text-cyan-400 shrink-0" />
        Tip: Always verify sender root domains, hover links safely before clicking, ignore extreme urgency, and confirm sensitive requests through an independent trusted channel.
      </div>
    </div>
  );
}
