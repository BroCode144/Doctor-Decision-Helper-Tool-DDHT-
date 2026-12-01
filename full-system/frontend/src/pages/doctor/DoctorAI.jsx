import { useEffect, useRef, useState } from "react";
import { useOutletContext } from "react-router-dom";
import { Bot, FileText, MessageSquare, RefreshCw, Send, Sparkles, UserRound } from "lucide-react";
import { api } from "../../lib/api";
import { AccessDenied, Button, ErrorState, Tabs, inputCls } from "../../components/ui";
import AIResult, { AILoading } from "../../features/ai/AIResult";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import { useAIModel } from "../../hooks/useAIModel";

const SUGGESTIONS = [
  "What previous consultations are recorded?",
  "What diagnoses are present?",
  "What prescriptions were recorded during the last consultation?",
  "When was the last consultation?",
  "Summarize the laboratory reports.",
  "What medical events occurred during 2026?",
];

function SummaryPanel({ patientId, profile, openDoc, onDenied }) {
  const ai = useAIModel();
  const [summary, setSummary] = useState(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const generate = async () => {
    setBusy(true);
    setErr(null);
    try {
      setSummary(await api.post(`/ai/patients/${patientId}/summary`));
    } catch (e) {
      if (e.isAccessDenied) onDenied(e);
      setErr(e);
    } finally {
      setBusy(false);
    }
  };
  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl bg-brand-700 p-5 text-white shadow-sm">
        <div>
          <p className="text-xs font-bold tracking-widest text-brand-100 uppercase">Patient History Summary</p>
          <p className="mt-1 font-display text-xl font-bold">{profile.name}</p>
          <p className="text-sm text-brand-100">Consultations, diagnoses, prescriptions, lab &amp; imaging reports and major events, with sources.</p>
        </div>
        <Button variant="secondary" icon={summary ? RefreshCw : Sparkles} loading={busy} onClick={generate}>
          {summary ? "Regenerate" : "Generate Summary"}
        </Button>
      </div>
      <ErrorState error={err} />
      {busy && <AILoading label={`Reading authorized records and documents, then writing the summary with ${ai.model}…`} />}
      {!busy && summary && <AIResult result={summary} variant="summary" onOpenDocument={openDoc} />}
      {!busy && !summary && !err && (
        <div className="rounded-2xl border border-dashed border-ink-200 bg-white p-10 text-center">
          <FileText className="mx-auto text-ink-300" size={32} />
          <p className="mt-2 font-semibold text-ink-700">No summary generated yet</p>
          <p className="text-sm text-ink-500">The summary is built only from this patient&apos;s authorized records. Every statement links to its source.</p>
        </div>
      )}
    </div>
  );
}

function ChatPanel({ patientId, openDoc, onDenied }) {
  const [question, setQuestion] = useState("");
  const [thread, setThread] = useState([]);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const endRef = useRef(null);
  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [thread, busy]);

  const ask = async (q) => {
    const text = (q ?? question).trim();
    if (text.length < 3 || busy) return;
    setBusy(true);
    setErr(null);
    setThread((t) => [...t, { id: Date.now(), question: text, result: null }]);
    setQuestion("");
    try {
      const res = await api.post(`/ai/patients/${patientId}/ask`, { question: text });
      setThread((t) => t.map((m, i) => (i === t.length - 1 ? { ...m, result: res } : m)));
    } catch (e) {
      if (e.isAccessDenied) onDenied(e);
      setErr(e);
      setThread((t) => t.slice(0, -1));
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="rounded-2xl border border-ink-100 bg-ink-50/40">
      <div className="max-h-[65vh] min-h-[280px] space-y-6 overflow-y-auto p-4 sm:p-6">
        {thread.length === 0 && (
          <div className="py-6 text-center">
            <MessageSquare className="mx-auto text-ink-300" size={32} />
            <p className="mt-2 font-semibold text-ink-700">Ask about this patient&apos;s records</p>
            <p className="text-sm text-ink-500">Answers come only from this patient&apos;s records, with sources. DDHT does not diagnose or recommend treatment.</p>
            <div className="mx-auto mt-4 flex max-w-2xl flex-wrap justify-center gap-2">
              {SUGGESTIONS.map((s) => (
                <button key={s} type="button" onClick={() => ask(s)} className="rounded-full border border-ink-200 bg-white px-3 py-1.5 text-xs font-medium text-ink-600 hover:border-brand-300 hover:bg-brand-50 hover:text-brand-800">{s}</button>
              ))}
            </div>
          </div>
        )}
        {thread.map((m) => (
          <div key={m.id} className="space-y-3">
            <div className="flex justify-end gap-2">
              <p className="max-w-[80%] rounded-2xl rounded-tr-sm bg-brand-600 px-4 py-2.5 text-sm text-white shadow-sm">{m.question}</p>
              <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-ink-200 text-ink-600"><UserRound size={16} /></span>
            </div>
            <div className="flex gap-2">
              <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-brand-100 text-brand-700"><Bot size={16} /></span>
              <div className="min-w-0 flex-1">
                {m.result ? <AIResult result={m.result} variant="answer" onOpenDocument={openDoc} /> : (
                  <div className="inline-flex items-center gap-2 rounded-2xl bg-white px-4 py-3 text-sm text-ink-500 shadow-sm">
                    <span className="flex gap-1">{[0, 1, 2].map((i) => <span key={i} className="h-2 w-2 animate-bounce rounded-full bg-brand-400" style={{ animationDelay: `${i * 120}ms` }} />)}</span>
                    Searching records and documents…
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
        <div ref={endRef} />
      </div>
      <div className="border-t border-ink-100 bg-white p-3 sm:p-4">
        <ErrorState error={err} />
        <form onSubmit={(e) => { e.preventDefault(); ask(); }} className="mt-0 flex gap-2">
          <input className={inputCls} value={question} onChange={(e) => setQuestion(e.target.value)} maxLength={1000}
            placeholder="e.g. What was the LDL cholesterol in the latest lab report?" aria-label="Question" />
          <Button type="submit" icon={Send} loading={busy} disabled={question.trim().length < 3}>Ask Question</Button>
        </form>
        {thread.length > 0 && (
          <div className="mt-2 flex gap-2 overflow-x-auto pb-1">
            {SUGGESTIONS.map((s) => (
              <button key={s} type="button" disabled={busy} onClick={() => ask(s)} className="shrink-0 rounded-full border border-ink-200 px-3 py-1 text-xs text-ink-600 hover:bg-brand-50 disabled:opacity-50">{s}</button>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default function DoctorAI() {
  const { patientId, profile } = useOutletContext();
  const [viewer, openDoc] = useDocumentViewer();
  const [tab, setTab] = useState("summary");
  const ai = useAIModel();
  const [denied, setDenied] = useState(null);
  if (denied) return <AccessDenied reason={denied.reason} access={denied.access} />;
  return (
    <div className="space-y-4">
      {viewer}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Tabs active={tab} onChange={setTab} tabs={[{ value: "summary", label: "History summary" }, { value: "chat", label: "Ask questions" }]} />
        <p className="text-xs text-ink-400">Single DDHT AI agent · {ai.model}{ai.provider ? ` via ${ai.provider}` : ""} · authorized records only</p>
      </div>
      {/* Both panels stay mounted so switching tabs keeps the summary and the conversation. */}
      <div className={tab === "summary" ? "" : "hidden"}><SummaryPanel patientId={patientId} profile={profile} openDoc={openDoc} onDenied={setDenied} /></div>
      <div className={tab === "chat" ? "" : "hidden"}><ChatPanel patientId={patientId} openDoc={openDoc} onDenied={setDenied} /></div>
    </div>
  );
}
