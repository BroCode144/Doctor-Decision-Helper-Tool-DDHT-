import { useMemo, useRef, useState } from "react";
import {
  Activity,
  AlertTriangle,
  CalendarClock,
  Check,
  ClipboardList,
  Copy,
  FileText,
  FlaskConical,
  GitCompare,
  HeartPulse,
  History,
  Info,
  Pill,
  Scan,
  ShieldAlert,
  Sparkles,
  Stethoscope,
  TrendingUp,
} from "lucide-react";
import { formatDate, formatDateTime } from "../../lib/format";
import { parseBlocks, toSections } from "../../lib/markdown";
import { Blocks } from "./RichText";

const SECTION_STYLE = [
  [/consult/i, Stethoscope, "bg-sky-50 text-sky-700"],
  [/diagnos/i, HeartPulse, "bg-red-50 text-red-700"],
  [/prescri|medicat/i, Pill, "bg-violet-50 text-violet-700"],
  [/lab/i, FlaskConical, "bg-amber-50 text-amber-700"],
  [/imag/i, Scan, "bg-indigo-50 text-indigo-700"],
  [/chronolog|event|timeline/i, CalendarClock, "bg-brand-50 text-brand-700"],
  [/recent/i, History, "bg-ink-100 text-ink-700"],
  [/change|differen/i, TrendingUp, "bg-orange-50 text-orange-700"],
  [/similar/i, GitCompare, "bg-teal-50 text-teal-700"],
  [/note|limitation/i, Info, "bg-ink-100 text-ink-600"],
];

function sectionStyle(title = "") {
  const hit = SECTION_STYLE.find(([re]) => re.test(title));
  return hit ? [hit[1], hit[2]] : [Sparkles, "bg-brand-50 text-brand-700"];
}

const SOURCE_ICON = {
  CONSULTATION: Stethoscope, DIAGNOSIS: HeartPulse, PRESCRIPTION: Pill, LAB_REPORT: FlaskConical,
  IMAGING: Scan, DISCHARGE_SUMMARY: ClipboardList, MEDICAL_HISTORY: ClipboardList,
};

const COLLAPSED_COUNT = 4;

function Sources({ sources, active, expanded, setExpanded, registerRef, onOpenDocument }) {
  if (!sources?.length) return null;
  const shown = expanded ? sources : sources.slice(0, COLLAPSED_COUNT);
  return (
    <div className="mt-6">
      <p className="mb-2 flex items-center gap-2 text-xs font-bold tracking-wider text-ink-400 uppercase">
        <FileText size={14} /> Sources ({sources.length}) — click a citation chip to jump here
      </p>
      <div className="grid gap-2 sm:grid-cols-2">
        {shown.map((s) => {
          const Icon = SOURCE_ICON[s.record_type] || FileText;
          const on = active === s.ref;
          return (
            <div key={s.ref + s.source_id} ref={(el) => registerRef(s.ref, el)}
              className={`flex gap-3 rounded-xl border p-3 transition-all ${on ? "border-brand-400 bg-brand-50 ring-2 ring-brand-200" : "border-ink-100 bg-white"}`}>
              <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-ink-100 text-ink-600"><Icon size={16} /></span>
              <div className="min-w-0 flex-1">
                <div className="flex flex-wrap items-center gap-1.5">
                  <span className="rounded-md bg-brand-100 px-1.5 py-px text-[10px] font-bold text-brand-700">{s.ref}</span>
                  <span className="text-xs font-semibold text-ink-500">{s.record_type_label} · {formatDate(s.date)}</span>
                </div>
                <p className="mt-0.5 truncate text-sm font-semibold text-ink-900" title={s.title}>{s.title}</p>
                <p className="text-[11px] text-ink-400">
                  {s.record_id ? `Record ${s.record_id}` : `${s.kind} ${s.source_id}`}
                  {s.document_id && (
                    <> · <button type="button" onClick={() => onOpenDocument?.(s.document_id)} className="font-semibold text-brand-700 hover:underline">Open {s.document_id}</button></>
                  )}
                </p>
                {s.excerpt && <p className="mt-1 line-clamp-2 text-[11px] text-ink-500 italic">“{s.excerpt}…”</p>}
              </div>
            </div>
          );
        })}
      </div>
      {sources.length > COLLAPSED_COUNT && (
        <button type="button" onClick={() => setExpanded(!expanded)} className="mt-2 text-xs font-semibold text-brand-700 hover:underline">
          {expanded ? "Show fewer sources" : `Show all ${sources.length} sources`}
        </button>
      )}
    </div>
  );
}

function CopyButton({ text }) {
  const [done, setDone] = useState(false);
  return (
    <button type="button" onClick={() => navigator.clipboard?.writeText(text).then(() => { setDone(true); setTimeout(() => setDone(false), 1500); })}
      className="inline-flex items-center gap-1 rounded-lg px-2 py-1 text-xs font-semibold text-ink-500 hover:bg-ink-100 hover:text-ink-800">
      {done ? <Check size={13} /> : <Copy size={13} />} {done ? "Copied" : "Copy"}
    </button>
  );
}

/**
 * Renders an answer from the DDHT agent.
 * variant: "summary" (section cards), "answer" (single flowing answer), "compare".
 */
export default function AIResult({ result, variant = "answer", onOpenDocument }) {
  const refs = useRef({});
  const [active, setActive] = useState(null);
  const [expanded, setExpanded] = useState(false);
  const blocks = useMemo(() => parseBlocks(result?.answer || ""), [result]);
  const sections = useMemo(() => toSections(blocks), [blocks]);
  const sourceIndex = useMemo(() => Object.fromEntries((result?.sources || []).map((s) => [s.ref, s])), [result]);
  if (!result) return null;

  const onCite = (ref) => {
    setActive(ref);
    setExpanded(true);
    // Wait a frame so an expanded (previously hidden) source exists before scrolling to it.
    requestAnimationFrame(() => refs.current[ref]?.scrollIntoView({ behavior: "smooth", block: "center" }));
    setTimeout(() => setActive((a) => (a === ref ? null : a)), 2500);
  };
  const registerRef = (ref, el) => {
    refs.current[ref] = el;
  };

  const special = result.safety_refusal || result.insufficient_information;

  return (
    <div>
      {result.warnings?.length > 0 && (
        <div className="mb-3 flex gap-2 rounded-xl border border-amber-200 bg-amber-50 px-3 py-2 text-xs text-amber-800">
          <AlertTriangle size={14} className="mt-0.5 shrink-0" /> {result.warnings.join(" ")}
        </div>
      )}
      {result.safety_refusal && (
        <div className="flex gap-3 rounded-2xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
          <ShieldAlert size={20} className="shrink-0" />
          <div><p className="font-bold">Not answered: treatment / prescribing request</p><p className="mt-1">{result.answer}</p></div>
        </div>
      )}
      {!result.safety_refusal && result.insufficient_information && (
        <div className="flex gap-3 rounded-2xl border border-sky-200 bg-sky-50 p-4 text-sm text-sky-900">
          <AlertTriangle size={20} className="shrink-0" />
          <div><p className="font-bold">Not found in the patient&apos;s records</p><p className="mt-1">{result.answer}</p></div>
        </div>
      )}

      {!special && variant !== "answer" && sections.length > 1 && (
        <div className="grid gap-4 md:grid-cols-2">
          {sections.map((sec, i) => {
            const [Icon, tone] = sectionStyle(sec.title || "");
            const wide = sec.blocks.some((b) => b.type === "table") || (variant === "compare" && /differen|change/i.test(sec.title || ""));
            return (
              <section key={i} className={`rounded-2xl border border-ink-100 bg-white p-4 shadow-sm ${wide ? "md:col-span-2" : ""}`}>
                {sec.title && (
                  <header className="mb-3 flex items-center gap-2.5">
                    <span className={`rounded-lg p-1.5 ${tone}`}><Icon size={16} /></span>
                    <h3 className="font-display text-[15px] font-bold text-ink-900">{sec.title}</h3>
                  </header>
                )}
                <Blocks blocks={sec.blocks} onCite={onCite} sourceIndex={sourceIndex} />
              </section>
            );
          })}
        </div>
      )}

      {!special && (variant === "answer" || sections.length <= 1) && (
        <div className="rounded-2xl border border-ink-100 bg-white p-4">
          <Blocks blocks={blocks.filter((b, i) => !(i === 0 && b.type === "h" && b.level <= 2 && variant !== "answer"))} onCite={onCite} sourceIndex={sourceIndex} />
        </div>
      )}

      <Sources sources={result.sources} active={active} expanded={expanded} setExpanded={setExpanded} registerRef={registerRef} onOpenDocument={onOpenDocument} />

      <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-ink-100 pt-3">
        <p className="flex items-center gap-1.5 text-[11px] text-ink-400">
          <Activity size={12} /> {result.disclaimer} {result.model ? `· ${result.model}` : ""} · {formatDateTime(result.generated_at)}
        </p>
        {!special && <CopyButton text={result.answer} />}
      </div>
    </div>
  );
}

export function AILoading({ label }) {
  return (
    <div className="space-y-3" role="status" aria-live="polite">
      <p className="flex items-center gap-2 text-sm font-semibold text-brand-700">
        <Sparkles size={16} className="animate-pulse" /> {label}
      </p>
      <div className="grid gap-4 md:grid-cols-2">
        {[0, 1, 2, 3].map((i) => (
          <div key={i} className="animate-pulse rounded-2xl border border-ink-100 bg-white p-4">
            <div className="mb-3 h-4 w-1/3 rounded bg-ink-100" />
            <div className="space-y-2">
              <div className="h-3 w-full rounded bg-ink-100" />
              <div className="h-3 w-5/6 rounded bg-ink-100" />
              <div className="h-3 w-2/3 rounded bg-ink-100" />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
