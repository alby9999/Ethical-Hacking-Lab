/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        cyber: {
          bg: '#040814',
          surface: '#0a1226',
          panel: '#0f1a36',
          blue: '#3b82f6',
          cyan: '#06b6d4',
          violet: '#8b5cf6',
          emerald: '#10b981',
          amber: '#f59e0b',
          rose: '#f43f5e',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'ui-monospace', 'monospace'],
      },
      boxShadow: {
        'glow-cyan': '0 0 24px -6px rgba(6, 182, 212, 0.45)',
        'glow-blue': '0 0 24px -6px rgba(59, 130, 246, 0.45)',
        'glow-violet': '0 0 24px -6px rgba(139, 92, 246, 0.45)',
      },
    },
  },
  plugins: [],
};
