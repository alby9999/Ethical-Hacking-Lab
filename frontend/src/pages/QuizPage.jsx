import React, { useEffect, useRef, useState } from 'react';
import {
  Award,
  CheckCircle2,
  Clock,
  GraduationCap,
  Play,
  RotateCcw,
  ShieldCheck,
  XCircle,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';
import LoadingSpinner from '../components/LoadingSpinner';

function formatClock(sec) {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export default function QuizPage() {
  const { notify, notifyBadges } = useToast();
  const [levels, setLevels] = useState([]);
  const [loadingLevels, setLoadingLevels] = useState(true);

  const [activeQuiz, setActiveQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [currentIdx, setCurrentIdx] = useState(0);
  const [secondsLeft, setSecondsLeft] = useState(0);
  const [startTime, setStartTime] = useState(0);
  const [report, setReport] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const timerRef = useRef(null);

  const fetchLevels = () => {
    setLoadingLevels(true);
    apiRequest('/api/quiz/levels')
      .then((d) => setLevels(d.levels || []))
      .catch((err) => notify(err.message, 'error'))
      .finally(() => setLoadingLevels(false));
  };

  useEffect(() => {
    fetchLevels();
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, []);

  const submitQuiz = async (quizObj = activeQuiz, chosen = answers) => {
    if (!quizObj || submitting) return;
    if (timerRef.current) clearInterval(timerRef.current);
    setSubmitting(true);
    const elapsed = Math.max(1, Math.round((Date.now() - startTime) / 1000));
    try {
      const data = await apiRequest('/api/quiz/submit', {
        method: 'POST',
        body: {
          level: quizObj.level,
          answers: chosen,
          time_taken_seconds: elapsed,
        },
      });
      setReport(data);
      notify(`Quiz complete! Score: ${data.score_percent}% (${data.correct_answers}/${data.total_questions})`, 'success');
      if (data.new_badges?.length) notifyBadges(data.new_badges);
      fetchLevels();
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setSubmitting(false);
    }
  };

  const startQuiz = async (level) => {
    try {
      const data = await apiRequest(`/api/quiz/${level}`);
      if (!data.questions?.length) {
        notify('No active questions found for this tier.', 'error');
        return;
      }
      setActiveQuiz(data);
      setAnswers({});
      setCurrentIdx(0);
      setReport(null);
      setSecondsLeft(data.time_limit_seconds);
      setStartTime(Date.now());

      if (timerRef.current) clearInterval(timerRef.current);
      timerRef.current = setInterval(() => {
        setSecondsLeft((prev) => {
          if (prev <= 1) {
            clearInterval(timerRef.current);
            submitQuiz(data, answers);
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    } catch (err) {
      notify(err.message, 'error');
    }
  };

  const backToLevels = () => {
    if (timerRef.current) clearInterval(timerRef.current);
    setActiveQuiz(null);
    setReport(null);
    setAnswers({});
  };

  if (loadingLevels && !activeQuiz) return <LoadingSpinner label="Loading cybersecurity quizzes..." />;

  // --- LEVEL SELECTOR ---
  if (!activeQuiz) {
    return (
      <div className="space-y-6">
        <div className="glass-card rounded-3xl p-6 border-violet-500/30">
          <span className="badge-pill bg-violet-500/15 text-violet-300 border border-violet-500/30 mb-2">
            Module 7 • Knowledge Assessment
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <GraduationCap className="h-7 w-7 text-violet-400" /> Cybersecurity Knowledge Quiz
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Choose a tier below. Each quiz is timed, scored server-side, and provides full explanations for every question to reinforce your learning.
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-5">
          {levels.map((lvl) => {
            const accent =
              lvl.level === 'beginner'
                ? 'border-cyan-500/30 text-cyan-300'
                : lvl.level === 'intermediate'
                ? 'border-blue-500/30 text-blue-300'
                : 'border-violet-500/35 text-violet-300';
            return (
              <div key={lvl.level} className={`glass-card glass-card-hover rounded-2xl p-6 border flex flex-col justify-between gap-5 ${accent}`}>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="badge-pill bg-slate-900 border border-slate-700 capitalize text-white">
                      {lvl.level}
                    </span>
                    <span className="text-xs text-slate-400 flex items-center gap-1">
                      <Clock className="h-3.5 w-3.5" /> {Math.round(lvl.time_limit_seconds / 60)} min
                    </span>
                  </div>
                  <h3 className="text-xl font-bold text-white">{lvl.title}</h3>
                  <p className="text-sm text-slate-400 leading-relaxed">{lvl.description}</p>
                  <div className="pt-2 flex items-center justify-between text-xs border-t border-slate-800/80">
                    <span className="text-slate-300 font-medium">{lvl.question_count} questions</span>
                    <span className="text-emerald-300 font-semibold">
                      Best: {lvl.best_score !== null ? `${lvl.best_score}%` : '—'}
                    </span>
                  </div>
                </div>
                <button onClick={() => startQuiz(lvl.level)} className="btn-primary w-full">
                  <Play className="h-4 w-4" /> Start {lvl.level.charAt(0).toUpperCase() + lvl.level.slice(1)} Quiz
                </button>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // --- FINAL PERFORMANCE REPORT ---
  if (report) {
    return (
      <div className="space-y-6 animate-fade-up">
        <div
          className={`glass-card rounded-3xl p-7 border flex flex-col md:flex-row md:items-center justify-between gap-6 ${
            report.passed ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-amber-500/40 bg-amber-500/5'
          }`}
        >
          <div className="flex items-center gap-4">
            <div className="h-16 w-16 rounded-2xl bg-slate-950/80 border border-white/10 flex items-center justify-center shrink-0">
              {report.passed ? (
                <Award className="h-9 w-9 text-emerald-400" />
              ) : (
                <ShieldCheck className="h-9 w-9 text-amber-400" />
              )}
            </div>
            <div>
              <p className="text-xs font-bold uppercase tracking-wider text-slate-400 capitalize">{report.level} Level Report</p>
              <h2 className="text-3xl font-extrabold text-white mt-0.5">
                {report.score_percent}% <span className="text-base font-medium text-slate-300">({report.correct_answers}/{report.total_questions} correct)</span>
              </h2>
              <p className="text-xs text-slate-400 mt-1">
                Time taken: {formatClock(report.time_taken_seconds)} • {report.passed ? 'Passed! Strong awareness demonstrated.' : 'Review the explanations below and try again.'}
              </p>
            </div>
          </div>
          <div className="flex flex-wrap gap-2.5">
            <button onClick={() => startQuiz(report.level)} className="btn-primary">
              <RotateCcw className="h-4 w-4" /> Retake Quiz
            </button>
            <button onClick={backToLevels} className="btn-secondary">
              Choose Another Level
            </button>
          </div>
        </div>

        <div className="space-y-3">
          <h3 className="text-base font-bold text-white px-1">Detailed Answer Review</h3>
          {report.breakdown.map((q, idx) => (
            <div
              key={q.id}
              className={`glass-card rounded-2xl p-5 border ${
                q.is_correct ? 'border-emerald-500/25' : 'border-rose-500/30'
              }`}
            >
              <div className="flex items-start justify-between gap-3">
                <p className="text-sm font-bold text-white">
                  {idx + 1}. {q.question_text}
                </p>
                {q.is_correct ? (
                  <CheckCircle2 className="h-5 w-5 text-emerald-400 shrink-0" />
                ) : (
                  <XCircle className="h-5 w-5 text-rose-400 shrink-0" />
                )}
              </div>
              <div className="grid sm:grid-cols-2 gap-2 mt-3 text-xs">
                {q.options.map((opt, oi) => {
                  const isCorrectOpt = oi === q.correct_index;
                  const isWrongPick = oi === q.selected_index && !isCorrectOpt;
                  return (
                    <div
                      key={oi}
                      className={`rounded-xl px-3 py-2 border ${
                        isCorrectOpt
                          ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200 font-medium'
                          : isWrongPick
                          ? 'bg-rose-500/15 border-rose-500/40 text-rose-200'
                          : 'bg-slate-950/60 border-slate-800 text-slate-400'
                      }`}
                    >
                      {opt}
                    </div>
                  );
                })}
              </div>
              <p className="text-xs text-slate-300 mt-3 rounded-xl bg-slate-950/60 border border-slate-800 p-3">
                <strong className="text-cyan-300">Explanation:</strong> {q.explanation}
              </p>
            </div>
          ))}
        </div>
      </div>
    );
  }

  // --- ACTIVE QUIZ RUNNER ---
  const q = activeQuiz.questions[currentIdx];
  const answeredCount = Object.keys(answers).length;
  const lowTime = secondsLeft < 60;

  return (
    <div className="max-w-3xl mx-auto space-y-5">
      <div className="glass-card rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <span className="text-xs font-bold uppercase tracking-wider text-cyan-400">{activeQuiz.level} Quiz</span>
          <p className="text-sm text-slate-300">
            Question <strong className="text-white">{currentIdx + 1}</strong> of {activeQuiz.questions.length} ({answeredCount} answered)
          </p>
        </div>
        <div
          className={`inline-flex items-center gap-2 rounded-xl px-3.5 py-2 font-mono text-sm font-bold border ${
            lowTime
              ? 'bg-rose-500/20 border-rose-500/45 text-rose-200 animate-pulse'
              : 'bg-slate-950 border-cyan-500/30 text-cyan-300'
          }`}
        >
          <Clock className="h-4 w-4" /> {formatClock(secondsLeft)}
        </div>
      </div>

      {/* Progress dots */}
      <div className="flex flex-wrap gap-1.5">
        {activeQuiz.questions.map((item, idx) => (
          <button
            key={item.id}
            type="button"
            onClick={() => setCurrentIdx(idx)}
            className={`h-7 w-7 rounded-lg text-xs font-bold transition border ${
              idx === currentIdx
                ? 'bg-cyan-500 text-slate-950 border-cyan-300'
                : answers[item.id] !== undefined
                ? 'bg-cyan-500/20 text-cyan-200 border-cyan-500/40'
                : 'bg-slate-900 text-slate-500 border-slate-800 hover:border-slate-600'
            }`}
          >
            {idx + 1}
          </button>
        ))}
      </div>

      <div className="glass-card rounded-3xl p-6 sm:p-8 space-y-6">
        <div>
          <span className="badge-pill bg-violet-500/15 text-violet-300 border border-violet-500/25 mb-3">
            {q.category}
          </span>
          <h2 className="text-lg sm:text-xl font-bold text-white leading-snug">{q.question_text}</h2>
        </div>

        <div className="space-y-3">
          {q.options.map((opt, oi) => {
            const selected = answers[q.id] === oi;
            return (
              <button
                key={oi}
                type="button"
                onClick={() => setAnswers((prev) => ({ ...prev, [q.id]: oi }))}
                className={`w-full text-left rounded-2xl p-4 border text-sm transition flex items-center gap-3 ${
                  selected
                    ? 'bg-cyan-500/20 border-cyan-400 text-white shadow-glow-cyan'
                    : 'bg-slate-950/60 border-slate-800 text-slate-300 hover:border-slate-600 hover:text-white'
                }`}
              >
                <span
                  className={`h-7 w-7 rounded-lg border flex items-center justify-center font-mono text-xs font-bold shrink-0 ${
                    selected ? 'bg-cyan-400 text-slate-950 border-cyan-300' : 'border-slate-700 text-slate-400'
                  }`}
                >
                  {String.fromCharCode(65 + oi)}
                </span>
                <span>{opt}</span>
              </button>
            );
          })}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-3 pt-4 border-t border-slate-800">
          <button
            type="button"
            onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
            disabled={currentIdx === 0}
            className="btn-secondary"
          >
            Previous
          </button>

          <div className="flex items-center gap-2.5">
            {currentIdx < activeQuiz.questions.length - 1 ? (
              <button
                type="button"
                onClick={() => setCurrentIdx((i) => Math.min(activeQuiz.questions.length - 1, i + 1))}
                className="btn-primary"
              >
                Next Question
              </button>
            ) : (
              <button
                type="button"
                disabled={submitting}
                onClick={() => submitQuiz()}
                className="btn-primary"
              >
                {submitting ? 'Submitting...' : 'Submit Quiz & View Report'}
              </button>
            )}
          </div>
        </div>
      </div>

      <div className="text-center">
        <button onClick={backToLevels} className="text-xs text-slate-500 hover:text-slate-300">
          Cancel & return to level selector
        </button>
      </div>
    </div>
  );
}
