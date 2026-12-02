import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowUpRight } from "lucide-react";
import DotField from "../../features/auth/DotField";

const still = () => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Counts from 0 up to the value once, when it first appears. */
export function useCountUp(value, ms = 900) {
  const [n, setN] = useState(() => (still() ? value : 0));
  useEffect(() => {
    if (typeof value !== "number" || still()) return undefined;
    let raf = 0;
    const t0 = performance.now();
    const tick = (t) => {
      const k = Math.min(1, (t - t0) / ms);
      setN(Math.round(value * (1 - (1 - k) ** 3)));
      if (k < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [value, ms]);
  return typeof value === "number" ? n : value;
}

/** Live clock that ticks every 30 s. */
export function useNow(every = 30_000) {
  const [now, setNow] = useState(() => new Date());
  useEffect(() => {
    const id = setInterval(() => setNow(new Date()), every);
    return () => clearInterval(id);
  }, [every]);
  return now;
}

export function greeting(now) {
  const h = now.getHours();
  return h < 12 ? "Good morning" : h < 17 ? "Good afternoon" : "Good evening";
}

/** Dark banner at the top of a dashboard, with the moving dots from the sign-in page. */
export function HeroBanner({ eyebrow, title, subtitle, chips = [], actions, side }) {
  return (
    <section className="animate-rise-in relative overflow-hidden rounded-3xl bg-[#0b0d12] px-6 py-7 text-white shadow-lg sm:px-8">
      <div className="pointer-events-none absolute inset-0 opacity-70" aria-hidden="true"><DotField gap={26} radius={120} /></div>
      <div className="pointer-events-none absolute -right-20 -top-24 h-64 w-64 rounded-full bg-brand-600/30 blur-3xl" aria-hidden="true" />
      <div className="absolute inset-x-0 top-0 h-1 bg-brand-600" aria-hidden="true" />
      <div className="relative flex flex-wrap items-end justify-between gap-6">
        <div className="min-w-0">
          {eyebrow && <p className="text-sm text-white/60">{eyebrow}</p>}
          <h1 className="mt-1 font-display text-2xl font-bold sm:text-3xl">{title}</h1>
          {subtitle && <p className="mt-1.5 max-w-xl text-sm text-white/70">{subtitle}</p>}
          {chips.length > 0 && (
            <div className="mt-4 flex flex-wrap gap-2">
              {chips.map((c) => (
                <span key={c.label} className="inline-flex items-center gap-1.5 rounded-full bg-white/10 px-3 py-1 text-xs font-semibold text-white/90 ring-1 ring-white/15 backdrop-blur">
                  {c.icon && <c.icon size={13} />}{c.label}
                </span>
              ))}
            </div>
          )}
          {actions && <div className="mt-5 flex flex-wrap gap-2">{actions}</div>}
        </div>
        {side}
      </div>
    </section>
  );
}

const TONES = {
  brand: ["bg-brand-50 text-brand-700", "from-brand-500/15", "var(--color-brand-600)"],
  sky: ["bg-sky-50 text-sky-700", "from-sky-500/15", "#0ea5e9"],
  amber: ["bg-amber-50 text-amber-700", "from-amber-500/15", "#f59e0b"],
  rose: ["bg-red-50 text-red-700", "from-red-500/15", "#ef4444"],
  green: ["bg-green-50 text-green-700", "from-green-500/15", "#22c55e"],
  ink: ["bg-ink-100 text-ink-700", "from-ink-500/10", "#64748b"],
};

/** Number tile: counts up, lifts on hover, optional progress bar, opens a page when clicked. */
export function LiveStat({ label, value, icon: Icon, tone = "brand", hint, to, of, delay = 0 }) {
  const n = useCountUp(value);
  const [chip, glow, color] = TONES[tone] || TONES.brand;
  const pct = of ? Math.round((value / Math.max(of, 1)) * 100) : null;
  const body = (
    <div style={{ "--delay": `${delay}ms` }}
      className={`animate-rise-in group relative h-full overflow-hidden rounded-2xl border border-ink-100 bg-white p-5 shadow-sm transition duration-200 hover:-translate-y-1 hover:shadow-lg ${to ? "cursor-pointer" : ""}`}>
      <div className={`pointer-events-none absolute inset-0 bg-gradient-to-br ${glow} to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100`} />
      <div className="relative flex items-center justify-between">
        <p className="text-sm font-medium text-ink-500">{label}</p>
        {Icon && <span className={`rounded-xl p-2 transition-transform duration-300 group-hover:scale-110 group-hover:rotate-6 ${chip}`}><Icon size={18} /></span>}
      </div>
      <p className="relative mt-2 font-display text-3xl font-bold tabular-nums text-ink-900">{value == null ? "—" : n}</p>
      {pct != null && (
        <div className="relative mt-3 h-1.5 overflow-hidden rounded-full bg-ink-100">
          <div className="h-full rounded-full transition-[width] duration-1000 ease-out" style={{ width: `${pct}%`, background: color }} />
        </div>
      )}
      <div className="relative mt-1.5 flex items-center justify-between gap-2">
        {hint ? <p className="text-xs text-ink-400">{hint}</p> : <span />}
        {to && <ArrowUpRight size={15} className="text-ink-300 transition group-hover:translate-x-0.5 group-hover:-translate-y-0.5 group-hover:text-brand-600" />}
      </div>
    </div>
  );
  return to ? <Link to={to} className="block h-full rounded-2xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-300">{body}</Link> : body;
}

/** Ring chart. segments: [{label, value, color}] */
export function Donut({ segments, size = 148, stroke = 18, center, sub }) {
  const total = segments.reduce((s, x) => s + x.value, 0);
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const [drawn, setDrawn] = useState(still());
  useEffect(() => { const id = requestAnimationFrame(() => setDrawn(true)); return () => cancelAnimationFrame(id); }, []);
  let acc = 0;
  return (
    <div className="flex flex-wrap items-center gap-5">
      <div className="relative" style={{ width: size, height: size }}>
        <svg width={size} height={size} className="-rotate-90" role="img" aria-label={segments.map((s) => `${s.label}: ${s.value}`).join(", ")}>
          <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--color-ink-100)" strokeWidth={stroke} />
          {total > 0 && segments.map((s) => {
            const len = (s.value / total) * c;
            const el = (
              <circle key={s.label} cx={size / 2} cy={size / 2} r={r} fill="none" stroke={s.color} strokeWidth={stroke} strokeLinecap="butt"
                strokeDasharray={`${drawn ? len : 0} ${c}`} strokeDashoffset={-acc}
                style={{ transition: "stroke-dasharray 1s cubic-bezier(.22,1,.36,1)" }} />
            );
            acc += len;
            return el;
          })}
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="font-display text-2xl font-bold text-ink-900">{center ?? total}</span>
          {sub && <span className="text-xs text-ink-500">{sub}</span>}
        </div>
      </div>
      <ul className="space-y-2 text-sm">
        {segments.map((s) => (
          <li key={s.label} className="flex items-center gap-2">
            <span className="h-2.5 w-2.5 rounded-full" style={{ background: s.color }} />
            <span className="text-ink-600">{s.label}</span>
            <span className="font-semibold tabular-nums text-ink-900">{s.value}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

/** Horizontal bars that grow in. rows: [{label, value, color}] */
export function Bars({ rows }) {
  const max = Math.max(1, ...rows.map((r) => r.value));
  const [drawn, setDrawn] = useState(still());
  useEffect(() => { const id = requestAnimationFrame(() => setDrawn(true)); return () => cancelAnimationFrame(id); }, []);
  return (
    <ul className="space-y-3">
      {rows.map((r) => (
        <li key={r.label}>
          <div className="mb-1 flex justify-between text-sm"><span className="text-ink-600">{r.label}</span><span className="font-semibold tabular-nums text-ink-900">{r.value}</span></div>
          <div className="h-2.5 overflow-hidden rounded-full bg-ink-100">
            <div className="h-full rounded-full" style={{ width: drawn ? `${(r.value / max) * 100}%` : 0, background: r.color, transition: "width 1s cubic-bezier(.22,1,.36,1)" }} />
          </div>
        </li>
      ))}
    </ul>
  );
}

/** Small progress ring with a label inside. */
export function Ring({ pct, size = 96, color = "var(--color-brand-500)", label }) {
  const stroke = 9;
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const [drawn, setDrawn] = useState(still());
  useEffect(() => { const id = requestAnimationFrame(() => setDrawn(true)); return () => cancelAnimationFrame(id); }, []);
  return (
    <div className="relative" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90" aria-hidden="true">
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="rgba(255,255,255,.15)" strokeWidth={stroke} />
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke={color} strokeWidth={stroke} strokeLinecap="round"
          strokeDasharray={`${drawn ? (pct / 100) * c : 0} ${c}`} style={{ transition: "stroke-dasharray 1.1s cubic-bezier(.22,1,.36,1)" }} />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
        <span className="font-display text-xl font-bold">{pct}%</span>
        {label && <span className="text-[10px] leading-tight text-white/60">{label}</span>}
      </div>
    </div>
  );
}
