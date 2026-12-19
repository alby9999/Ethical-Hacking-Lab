import React, { useEffect, useState } from 'react';
import {
  Camera,
  Database,
  Laptop,
  Network,
  Radar,
  Router,
  Server,
  Shield,
  ShieldAlert,
  ShieldCheck,
} from 'lucide-react';
import { apiRequest } from '../api/client';
import { useToast } from '../components/CyberToast';
import LoadingSpinner from '../components/LoadingSpinner';

const ROLE_ICON = {
  Gateway: Router,
  'Web Server': Server,
  Database: Database,
  Workstation: Laptop,
  'IoT Device': Camera,
};

export default function NetworkSecurityLabPage() {
  const { notify, notifyBadges } = useToast();
  const [devices, setDevices] = useState([]);
  const [concepts, setConcepts] = useState([]);
  const [selectedId, setSelectedId] = useState('dev-db');
  const [firewallHardened, setFirewallHardened] = useState(false);
  const [scanResult, setScanResult] = useState(null);
  const [scanning, setScanning] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    apiRequest('/api/sim/network/devices')
      .then((d) => {
        setDevices(d.devices || []);
        setConcepts(d.concepts || []);
      })
      .catch((err) => notify(err.message, 'error'))
      .finally(() => setLoading(false));
  }, [notify]);

  const runScan = async (targetId = selectedId, hardened = firewallHardened) => {
    setScanning(true);
    try {
      const data = await apiRequest('/api/sim/network/scan', {
        method: 'POST',
        body: { device_id: targetId, firewall_hardened: hardened },
      });
      setScanResult(data);
      if (data.new_badges?.length) notifyBadges(data.new_badges);
    } catch (err) {
      notify(err.message, 'error');
    } finally {
      setScanning(false);
    }
  };

  if (loading) return <LoadingSpinner label="Building fictional RFC 5737 subnet topology..." />;

  const toggleFirewall = () => {
    const next = !firewallHardened;
    setFirewallHardened(next);
    if (scanResult) runScan(selectedId, next);
  };

  const stateBadge = (state) => {
    if (state === 'open') return 'bg-amber-500/20 text-amber-300 border-amber-500/35';
    if (state === 'filtered') return 'bg-cyan-500/15 text-cyan-300 border-cyan-500/30';
    return 'bg-slate-800 text-slate-400 border-slate-700';
  };

  const riskBadge = (risk) => {
    if (risk === 'Critical') return 'text-rose-300 font-bold';
    if (risk === 'High') return 'text-orange-300 font-semibold';
    if (risk === 'Medium') return 'text-amber-300';
    return 'text-emerald-300';
  };

  return (
    <div className="space-y-6">
      <div className="glass-card rounded-3xl p-6 border-emerald-500/30 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
        <div>
          <span className="badge-pill bg-emerald-500/15 text-emerald-300 border border-emerald-500/30 mb-2">
            Module 5 • Network Defense Simulator
          </span>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-white flex items-center gap-2.5">
            <Network className="h-7 w-7 text-emerald-400" /> Network Security Awareness Lab
          </h1>
          <p className="text-sm text-slate-400 mt-1.5 max-w-2xl">
            Inspect fictional RFC 5737 devices (`192.0.2.x`), explore TCP vs UDP ports, and apply simulated firewall rules to shrink attack surface — zero real network scanning occurs.
          </p>
        </div>

        <button
          type="button"
          onClick={toggleFirewall}
          className={`inline-flex items-center gap-2.5 rounded-xl px-4 py-3 text-xs font-bold border transition shrink-0 ${
            firewallHardened
              ? 'bg-emerald-500/20 border-emerald-400 text-emerald-200 shadow-glow-cyan'
              : 'bg-slate-900 border-slate-700 text-slate-300 hover:border-cyan-500/50'
          }`}
        >
          {firewallHardened ? <ShieldCheck className="h-4 w-4 text-emerald-400" /> : <Shield className="h-4 w-4 text-slate-400" />}
          Simulated Firewall: {firewallHardened ? 'HARDENED ON' : 'OFF (Default)'}
        </button>
      </div>

      {/* Interactive Device Picker & Scanner */}
      <div className="grid lg:grid-cols-12 gap-5">
        <div className="lg:col-span-5 space-y-3">
          <h3 className="text-sm font-bold text-white uppercase tracking-wider px-1">Select Fictional Subnet Device</h3>
          {devices.map((d) => {
            const Icon = ROLE_ICON[d.role] || Server;
            const active = selectedId === d.id;
            return (
              <button
                key={d.id}
                type="button"
                onClick={() => {
                  setSelectedId(d.id);
                  runScan(d.id, firewallHardened);
                }}
                className={`w-full text-left glass-card rounded-2xl p-4 border transition flex items-center justify-between gap-3 ${
                  active ? 'border-cyan-400/70 bg-cyan-500/10' : 'border-slate-800 hover:border-slate-700'
                }`}
              >
                <div className="flex items-center gap-3 min-w-0">
                  <div className="h-10 w-10 rounded-xl bg-slate-900 border border-slate-700 flex items-center justify-center shrink-0">
                    <Icon className="h-5 w-5 text-cyan-400" />
                  </div>
                  <div className="min-w-0">
                    <p className="text-sm font-bold text-white truncate">{d.name}</p>
                    <p className="text-xs font-mono text-slate-400">{d.ip} • {d.role}</p>
                  </div>
                </div>
                <span
                  className={`badge-pill shrink-0 ${
                    d.risk_level === 'High'
                      ? 'bg-rose-500/15 text-rose-300 border border-rose-500/30'
                      : d.risk_level === 'Medium'
                      ? 'bg-amber-500/15 text-amber-300 border border-amber-500/30'
                      : 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                  }`}
                >
                  {d.risk_level} Risk
                </span>
              </button>
            );
          })}
        </div>

        {/* Simulated Scan Output */}
        <div className="lg:col-span-7 glass-card rounded-2xl p-6 space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <Radar className={`h-5 w-5 text-cyan-400 ${scanning ? 'animate-spin' : ''}`} />
                Simulated Port Scanner Output
              </h3>
              <p className="text-xs text-slate-400 mt-0.5">
                {scanResult ? `${scanResult.device.name} (${scanResult.device.ip})` : 'Click a device or run scan below.'}
              </p>
            </div>
            <button onClick={() => runScan(selectedId, firewallHardened)} disabled={scanning} className="btn-primary text-xs py-2 px-4">
              {scanning ? 'Scanning...' : 'Scan Selected Node'}
            </button>
          </div>

          {!scanResult ? (
            <div className="rounded-2xl border border-dashed border-slate-700 p-10 text-center text-sm text-slate-400">
              Select any fictional device on the left to inspect its simulated open, filtered, and closed ports.
            </div>
          ) : (
            <div className="space-y-4 animate-fade-up">
              <div className="grid grid-cols-3 gap-3">
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className="text-xl font-extrabold text-amber-300">{scanResult.stats.open_ports}</p>
                  <p className="text-[10px] uppercase text-slate-400">Open Ports</p>
                </div>
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className="text-xl font-extrabold text-cyan-300">{scanResult.stats.filtered_or_closed}</p>
                  <p className="text-[10px] uppercase text-slate-400">Filtered / Closed</p>
                </div>
                <div className="rounded-xl bg-slate-950/70 border border-slate-800 p-3 text-center">
                  <p className={`text-xl font-extrabold ${scanResult.stats.high_risk_open > 0 ? 'text-rose-400' : 'text-emerald-400'}`}>
                    {scanResult.stats.high_risk_open}
                  </p>
                  <p className="text-[10px] uppercase text-slate-400">High-Risk Open</p>
                </div>
              </div>

              <div className="overflow-x-auto rounded-xl border border-slate-800">
                <table className="w-full text-left text-xs">
                  <thead className="bg-slate-950 text-slate-400 uppercase tracking-wider text-[10px]">
                    <tr>
                      <th className="py-2.5 px-3">Port</th>
                      <th className="py-2.5 px-3">Proto</th>
                      <th className="py-2.5 px-3">Service</th>
                      <th className="py-2.5 px-3">State</th>
                      <th className="py-2.5 px-3">Risk</th>
                      <th className="py-2.5 px-3">Security Note</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/80 bg-slate-950/50">
                    {scanResult.ports.map((p) => (
                      <tr key={`${p.port}-${p.protocol}`}>
                        <td className="py-2.5 px-3 font-mono font-bold text-white">{p.port}</td>
                        <td className="py-2.5 px-3 font-mono text-cyan-300">{p.protocol}</td>
                        <td className="py-2.5 px-3 text-slate-200 font-medium">{p.service}</td>
                        <td className="py-2.5 px-3">
                          <span className={`badge-pill border uppercase text-[10px] ${stateBadge(p.state)}`}>{p.state}</span>
                        </td>
                        <td className={`py-2.5 px-3 ${riskBadge(p.risk)}`}>{p.risk}</td>
                        <td className="py-2.5 px-3 text-slate-400">{p.note}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div className="rounded-xl border border-cyan-500/25 bg-cyan-500/5 p-3.5 text-xs text-slate-200 flex items-start gap-2.5">
                {scanResult.stats.high_risk_open > 0 ? (
                  <ShieldAlert className="h-4 w-4 text-rose-400 shrink-0 mt-0.5" />
                ) : (
                  <ShieldCheck className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                )}
                <span>{scanResult.recommendation}</span>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Educational Concept Cards */}
      <div className="grid md:grid-cols-2 gap-4">
        {concepts.map((c) => (
          <div key={c.title} className="glass-card rounded-2xl p-5 space-y-2">
            <h4 className="text-base font-bold text-cyan-300">{c.title}</h4>
            <p className="text-sm text-slate-300">{c.summary}</p>
            <ul className="list-disc list-inside text-xs text-slate-400 space-y-1 pt-1">
              {c.points.map((pt, i) => (
                <li key={i}>{pt}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}
