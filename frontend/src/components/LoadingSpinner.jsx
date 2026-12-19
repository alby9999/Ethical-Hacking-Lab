import React from 'react';
import { Shield } from 'lucide-react';

export default function LoadingSpinner({ label = 'Loading secure workspace...' }) {
  return (
    <div className="min-h-[45vh] flex flex-col items-center justify-center gap-4 text-center p-6">
      <div className="relative">
        <div className="h-14 w-14 rounded-2xl border-2 border-cyan-500/30 border-t-cyan-400 animate-spin" />
        <Shield className="h-6 w-6 text-cyan-400 absolute inset-0 m-auto animate-scan-pulse" />
      </div>
      <p className="text-sm text-slate-400 font-medium">{label}</p>
    </div>
  );
}
