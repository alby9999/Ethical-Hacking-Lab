import React, { createContext, useCallback, useContext, useState } from 'react';
import { Award, CheckCircle2, AlertTriangle, Info, X } from 'lucide-react';

const ToastContext = createContext(null);

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);

  const dismiss = useCallback((id) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const notify = useCallback((message, type = 'info', title = '') => {
    const id = Date.now() + Math.random();
    setToasts((prev) => [...prev, { id, message, type, title }]);
    setTimeout(() => dismiss(id), 4500);
  }, [dismiss]);

  const notifyBadges = useCallback((badges = []) => {
    badges.forEach((b) => {
      notify(`${b.title} (+${b.xp_value} XP)`, 'badge', 'Achievement Unlocked!');
    });
  }, [notify]);

  const iconFor = (type) => {
    if (type === 'success') return <CheckCircle2 className="h-5 w-5 text-emerald-400 shrink-0" />;
    if (type === 'error') return <AlertTriangle className="h-5 w-5 text-rose-400 shrink-0" />;
    if (type === 'badge') return <Award className="h-5 w-5 text-amber-400 shrink-0" />;
    return <Info className="h-5 w-5 text-cyan-400 shrink-0" />;
  };

  return (
    <ToastContext.Provider value={{ notify, notifyBadges }}>
      {children}
      <div className="fixed bottom-5 right-5 z-50 flex flex-col gap-2.5 max-w-sm w-full pointer-events-none px-4 sm:px-0">
        {toasts.map((t) => (
          <div
            key={t.id}
            className="pointer-events-auto glass-card rounded-xl p-3.5 flex items-start gap-3 animate-fade-up border-cyan-500/30"
          >
            {iconFor(t.type)}
            <div className="flex-1 min-w-0">
              {t.title && <p className="text-xs font-semibold text-amber-300 uppercase tracking-wider">{t.title}</p>}
              <p className="text-sm text-slate-100 leading-snug">{t.message}</p>
            </div>
            <button onClick={() => dismiss(t.id)} className="text-slate-400 hover:text-white">
              <X className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}

export function useToast() {
  return useContext(ToastContext);
}
