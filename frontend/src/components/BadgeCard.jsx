import React from 'react';
import {
  Award,
  Bug,
  DatabaseZap,
  GraduationCap,
  KeyRound,
  Lock,
  MailWarning,
  Network,
  ShieldCheck,
  Sparkles,
  Trophy,
} from 'lucide-react';

const ICON_MAP = {
  Sparkles,
  KeyRound,
  MailWarning,
  DatabaseZap,
  Network,
  Bug,
  GraduationCap,
  Award,
  ShieldCheck,
  Trophy,
};

export default function BadgeCard({ badge }) {
  const Icon = ICON_MAP[badge.icon_name] || Award;
  const unlocked = Boolean(badge.awarded_at);

  return (
    <div
      className={`rounded-2xl p-4 border transition-all ${
        unlocked
          ? 'glass-card border-cyan-500/35'
          : 'bg-slate-950/40 border-slate-800/70 opacity-60'
      }`}
    >
      <div className="flex items-start gap-3">
        <div
          className="h-11 w-11 rounded-xl flex items-center justify-center shrink-0 border border-white/10"
          style={{
            backgroundColor: unlocked ? `${badge.accent_color}22` : 'rgba(30,41,59,0.5)',
            color: unlocked ? badge.accent_color : '#64748b',
          }}
        >
          {unlocked ? <Icon className="h-5 w-5" /> : <Lock className="h-4 w-4" />}
        </div>
        <div className="min-w-0">
          <div className="flex items-center gap-2 flex-wrap">
            <h4 className={`text-sm font-semibold ${unlocked ? 'text-white' : 'text-slate-400'}`}>
              {badge.title}
            </h4>
            <span className="text-[10px] font-mono font-semibold text-amber-300 bg-amber-500/10 border border-amber-500/20 px-1.5 py-0.5 rounded-full">
              +{badge.xp_value} XP
            </span>
          </div>
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">{badge.description}</p>
          {unlocked && (
            <p className="text-[10px] text-emerald-400 mt-2 font-medium">
              Unlocked {new Date(badge.awarded_at.replace(' ', 'T') + 'Z').toLocaleDateString()}
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
