import { Activity, BrainCircuit, Candy, Droplet, Droplets, HeartPulse } from "lucide-react";
import { formatDate } from "../../lib/format";
import { Notice, ScoreStatus, Disclosure } from "./parts";

const ICONS = { cad_cleveland: BrainCircuit, ascvd_10y: HeartPulse, egfr: Droplets, fib4: Activity, anaemia: Droplet, glycaemia: Candy };

function InputRow({ i, onOpenDocument }) {
  return (
    <li className="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-0.5 py-1.5">
      <span className="text-ink-600">{i.label}</span>
      <span className="text-right">
        <span className="font-semibold text-ink-900">{i.value}{i.unit ? ` ${i.unit}` : ""}</span>
        <span className="block text-[11px] text-ink-400">
          {i.source}{i.date ? ` · ${formatDate(i.date)}` : ""}
          {i.document_id && onOpenDocument && (
            <>
              {" · "}
              <button type="button" onClick={() => onOpenDocument(i.document_id)} className="font-semibold text-brand-700 hover:underline">view report</button>
            </>
          )}
        </span>
      </span>
    </li>
  );
}

function ScoreCard({ s, onOpenDocument, missingHighlight }) {
  const Icon = ICONS[s.id] || Activity;
  const r = s.result;
  return (
    <article className="flex flex-col rounded-2xl border border-ink-100 bg-white p-5 shadow-sm">
      <header className="flex items-start justify-between gap-3">
        <div className="flex items-start gap-3">
          <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-700"><Icon size={19} /></span>
          <div>
            <h3 className="font-display text-base font-bold text-ink-900">{s.title}</h3>
            <p className="text-xs text-ink-500">{s.measures}</p>
          </div>
        </div>
        <ScoreStatus status={s.status} />
      </header>

      {r && (
        <div className="mt-4 rounded-xl bg-ink-50 px-4 py-3">
          {r.value !== null && (
            <p className="font-display text-3xl font-bold text-ink-900">{r.value}<span className="ml-1.5 text-sm font-semibold text-ink-500">{r.unit}</span></p>
          )}
          <p className={`${r.value !== null ? "mt-0.5 text-sm" : "text-sm"} font-semibold text-ink-700`}>{r.category}</p>
        </div>
      )}

      {s.drivers?.length > 0 && (
        <div className="mt-3">
          <p className="mb-1 text-[11px] font-bold tracking-wider text-ink-400 uppercase">What moved this estimate most</p>
          <ul className="space-y-1 text-sm">
            {s.drivers.map((d) => (
              <li key={d.input} className="flex items-center justify-between gap-3">
                <span className="text-ink-600">{d.label}</span>
                <span className={`text-xs font-semibold ${d.effect > 0 ? "text-amber-700" : "text-sky-700"}`}>{d.effect > 0 ? "raises" : "lowers"}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {s.missing.length > 0 && (
        <div className="mt-4">
          <Notice tone="warn">
            <p className="font-semibold">Cannot be calculated yet. Missing:</p>
            <ul className="mt-1 list-disc pl-4">
              {s.missing.map((m) => <li key={m.name} className={missingHighlight.has(m.name) ? "font-semibold" : ""}>{m.label}{m.hint ? ` (${m.hint})` : ""}</li>)}
            </ul>
            {s.missing.some((m) => m.type !== "info") && <p className="mt-1.5 text-xs">Fill these in under &quot;Values still needed&quot; further down, then press Recalculate.</p>}
          </Notice>
        </div>
      )}
      {s.warnings.map((w) => <div key={w} className="mt-3"><Notice tone="warn">{w}</Notice></div>)}

      {s.inputs.length > 0 && (
        <div className="mt-4">
          <p className="mb-1 text-[11px] font-bold tracking-wider text-ink-400 uppercase">Inputs used</p>
          <ul className="divide-y divide-ink-100 text-sm">{s.inputs.map((i) => <InputRow key={i.name} i={i} onOpenDocument={onOpenDocument} />)}</ul>
        </div>
      )}

      <div className="mt-4">
        <Disclosure title="How this is calculated">
          <dl className="space-y-2">
            <div><dt className="text-xs font-semibold text-ink-400 uppercase">Method</dt><dd>{s.formula}</dd></div>
            <div><dt className="text-xs font-semibold text-ink-400 uppercase">Published source</dt><dd>{s.reference}</dd></div>
            <div><dt className="text-xs font-semibold text-ink-400 uppercase">Limits</dt><dd>{s.limitation}</dd></div>
          </dl>
        </Disclosure>
      </div>
    </article>
  );
}

export default function ScoreCards({ scores, onOpenDocument, missingHighlight }) {
  return (
    <div className="grid gap-4 lg:grid-cols-2">
      {scores.map((s) => <ScoreCard key={s.id} s={s} onOpenDocument={onOpenDocument} missingHighlight={missingHighlight} />)}
    </div>
  );
}
