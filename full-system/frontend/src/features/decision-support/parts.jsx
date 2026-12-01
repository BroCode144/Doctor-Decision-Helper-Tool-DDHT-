import { useState } from "react";
import { CheckCircle2, ChevronDown, CircleDashed, Info, MinusCircle, TrendingDown, TrendingUp } from "lucide-react";
import { formatDate } from "../../lib/format";
import { StatusBadge } from "../../components/ui";

/** Small building blocks shared by the Decision Support sections. */

export function Disclosure({ title, children, defaultOpen = false }) {
  const [open, setOpen] = useState(defaultOpen);
  return (
    <div className="rounded-xl border border-ink-100">
      <button type="button" onClick={() => setOpen((o) => !o)} aria-expanded={open}
        className="flex w-full items-center justify-between gap-2 px-3 py-2 text-left text-sm font-semibold text-ink-700 hover:bg-ink-50">
        {title}
        <ChevronDown size={16} className={`shrink-0 text-ink-400 transition-transform ${open ? "rotate-180" : ""}`} />
      </button>
      {open && <div className="border-t border-ink-100 px-3 py-3 text-sm text-ink-600">{children}</div>}
    </div>
  );
}

export function Notice({ tone = "info", icon: Icon = Info, children }) {
  const tones = {
    info: "border-sky-200 bg-sky-50 text-sky-900",
    warn: "border-amber-200 bg-amber-50 text-amber-900",
    danger: "border-red-200 bg-red-50 text-red-900",
  };
  return (
    <div role={tone === "info" ? undefined : "note"} className={`flex items-start gap-2.5 rounded-xl border px-3.5 py-3 text-sm ${tones[tone]}`}>
      <Icon size={17} className="mt-0.5 shrink-0" />
      <div className="min-w-0 flex-1">{children}</div>
    </div>
  );
}

const SCORE_STATUS = {
  ok: ["success", "Calculated", CheckCircle2],
  needs_input: ["warning", "Needs input", CircleDashed],
  not_applicable: ["neutral", "Not applicable", MinusCircle],
};

export function ScoreStatus({ status }) {
  const [variant, label] = SCORE_STATUS[status] || SCORE_STATUS.needs_input;
  return <StatusBadge variant={variant}>{label}</StatusBadge>;
}

export function TrendArrow({ direction, flag }) {
  if (!direction || direction === "unchanged") return <span className="text-xs text-ink-400">no change</span>;
  const Icon = direction === "up" ? TrendingUp : TrendingDown;
  return (
    <span className="inline-flex items-center gap-1 text-xs font-semibold text-ink-600" title={`Compared with the earliest report on file`}>
      <Icon size={14} className={flag ? "text-amber-600" : "text-ink-500"} /> {direction === "up" ? "rising" : "falling"}
    </span>
  );
}

/** Tiny line chart of one lab test over time, drawn as inline SVG (no chart library). */
export function Sparkline({ points, unit, label }) {
  const W = 168, H = 52, PAD = 6;
  const vals = points.map((p) => p.value);
  const lo = Math.min(...vals), hi = Math.max(...vals);
  const span = hi - lo || 1;
  const x = (i) => PAD + (i * (W - PAD * 2)) / Math.max(points.length - 1, 1);
  const y = (v) => H - PAD - ((v - lo) / span) * (H - PAD * 2);
  const path = points.map((p, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(p.value).toFixed(1)}`).join(" ");
  const first = points[0], last = points[points.length - 1];
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="h-[52px] w-full" role="img"
      aria-label={`${label}: ${first.value} ${unit} on ${formatDate(first.date)} to ${last.value} ${unit} on ${formatDate(last.date)}`}>
      <path d={path} fill="none" stroke="var(--color-brand-500)" strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />
      {points.map((p, i) => (
        <circle key={p.date + i} cx={x(i)} cy={y(p.value)} r="3.5" fill={p.flag ? "var(--color-amber-500, #f59e0b)" : "var(--surface, #fff)"} stroke="var(--color-brand-600)" strokeWidth="2" />
      ))}
    </svg>
  );
}
