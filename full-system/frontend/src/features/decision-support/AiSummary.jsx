import { useEffect, useRef, useState } from "react";
import { useOutletContext } from "react-router-dom";
import { Sparkles, Zap } from "lucide-react";
import { api } from "../../lib/api";
import { Button, ErrorState, StatusBadge } from "../../components/ui";
import { Disclosure, Notice } from "./parts";

function renderLine(line, i) {
  const parts = line.split(/(\[F\d+\])/g).map((p, k) =>
    /^\[F\d+\]$/.test(p) ? <span key={k} className="mx-0.5 rounded bg-brand-50 px-1 py-0.5 align-baseline text-[11px] font-bold text-brand-700">{p.slice(1, -1)}</span> : p);
  if (line.startsWith("### ")) return <h4 key={i} className="mt-3 text-sm font-bold text-ink-900 first:mt-0">{line.slice(4)}</h4>;
  if (/^[-*] /.test(line)) return <li key={i} className="ml-4 list-disc text-sm text-ink-700">{parts.map((p) => (typeof p === "string" ? p.replace(/^[-*] /, "") : p))}</li>;
  return line.trim() ? <p key={i} className="text-sm text-ink-700">{parts}</p> : null;
}

/** "At a glance": a recap after the symptoms, results, scores and medicine check, written automatically when the page
 *  opens (and again after Recalculate, so it includes values the doctor just filled in). The AI only restates computed
 *  facts; the text is checked. */
export default function AiSummary({ inputs }) {
  const { patientId } = useOutletContext();
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const [res, setRes] = useState(null);

  const key = JSON.stringify(inputs);
  const last = useRef(null);
  const run = async () => {
    setBusy(true);
    setErr(null);
    try {
      setRes(await api.post(`/decision-support/patients/${patientId}/explain`, inputs));
    } catch (e) {
      setErr(e);
    } finally {
      setBusy(false);
    }
  };

  useEffect(() => {
    if (last.current === key) return;
    last.current = key;
    run();
  }, [key]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <section className="rounded-2xl border-2 border-brand-300 bg-gradient-to-br from-brand-50 to-white shadow-md">
      <header className="flex items-start justify-between gap-3 border-b border-brand-100 px-5 py-4">
        <div className="min-w-0 flex-1">
          <p className="flex items-center gap-1.5 text-xs font-bold tracking-widest text-brand-700 uppercase"><Zap size={14} /> Recap of this page</p>
          <h2 className="mt-0.5 font-display text-lg font-bold text-ink-900">At a glance</h2>
          <p className="mt-0.5 text-sm text-ink-500">An AI model restates the results on this page in plain words. It cannot calculate or add anything; each line cites its fact (F1, F2…).</p>
        </div>
        <div className="shrink-0"><Button variant="secondary" icon={Sparkles} loading={busy} onClick={run}>Write again</Button></div>
      </header>
      <div className="p-5">
      <ErrorState error={err} />
      {busy && <p className="text-sm text-ink-500">Writing the summary from the computed facts…</p>}
      {res && !busy && (
        <div className="space-y-3">
          <div className="flex flex-wrap items-center gap-2">
            {res.mode === "ai" ? <StatusBadge variant="success">AI-written, passed the safety check · {res.model}</StatusBadge> : <StatusBadge variant="neutral">Plain list of facts (no AI text used)</StatusBadge>}
          </div>
          {res.notice && <Notice tone="warn">{res.notice}</Notice>}
          <div className="space-y-1 rounded-xl bg-white px-4 py-3 ring-1 ring-brand-100"><ul>{res.text.split("\n").map(renderLine)}</ul></div>
          <Disclosure title={`The ${res.facts.length} facts it was written from`}>
            <ol className="space-y-1.5">
              {res.facts.map((f) => <li key={f.label}><span className="mr-1.5 rounded bg-brand-50 px-1 py-0.5 text-[11px] font-bold text-brand-700">{f.label}</span>{f.text}</li>)}
            </ol>
          </Disclosure>
        </div>
      )}
      </div>
    </section>
  );
}
