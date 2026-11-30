import { useState } from "react";
import { useOutletContext } from "react-router-dom";
import { AlertTriangle, ChevronDown, GitCompare } from "lucide-react";
import { api } from "../../lib/api";
import { formatDate } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AccessDenied, Button, Card, EmptyState, ErrorState, Field, Loading, Select } from "../../components/ui";
import AIResult, { AILoading } from "../../features/ai/AIResult";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import { useAIModel } from "../../hooks/useAIModel";

function ReportPane({ label, report, tone }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="rounded-2xl border border-ink-100 bg-white p-4 shadow-sm">
      <span className={`rounded-md px-2 py-0.5 text-[11px] font-extrabold tracking-widest ${tone}`}>{label}</span>
      <p className="mt-2 font-display font-bold text-ink-900">{report.title}</p>
      <p className="text-xs text-ink-500">{report.record_type_label} · {formatDate(report.date)} · {report.document_id}</p>
      <button type="button" onClick={() => setOpen((o) => !o)} className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-brand-700">
        <ChevronDown size={14} className={`transition-transform ${open ? "rotate-180" : ""}`} /> {open ? "Hide" : "Show"} extracted text
      </button>
      {open && <pre className="mt-2 max-h-72 overflow-auto rounded-xl bg-ink-50 p-3 font-sans text-xs whitespace-pre-wrap text-ink-800">{report.text || "No extracted text."}</pre>}
    </div>
  );
}

export default function DoctorCompare() {
  const { patientId } = useOutletContext();
  const [viewer, openDoc] = useDocumentViewer();
  const ai = useAIModel();
  const docs = useApi(() => api.get(`/patients/${patientId}/documents`), [patientId]);
  const [a, setA] = useState("");
  const [b, setB] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const [result, setResult] = useState(null);

  if (docs.loading) return <Loading />;
  if (docs.error?.isAccessDenied) return <AccessDenied reason={docs.error.reason} access={docs.error.access} />;
  if (docs.error) return <ErrorState error={docs.error} onRetry={docs.reload} />;
  if (err?.isAccessDenied) return <AccessDenied reason={err.reason} access={err.access} />;

  const usable = docs.data.filter((d) => d.extraction_status === "EXTRACTED");
  const options = usable.map((d) => ({ value: d.id, label: `${formatDate(d.document_date)} — ${d.title} (${d.document_type_label})` }));
  const typeOf = (id) => usable.find((d) => d.id === id)?.document_type;
  const mismatch = a && b && typeOf(a) !== typeOf(b);

  const compare = async () => {
    setBusy(true);
    setErr(null);
    setResult(null);
    try {
      setResult(await api.post(`/ai/patients/${patientId}/compare`, { document_a_id: a, document_b_id: b }));
    } catch (e) {
      setErr(e);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="space-y-6">
      {viewer}
      <Card title="Compare two reports" subtitle="Pick two text-based reports for this patient. Comparing reports of the same type (e.g. two lipid panels) gives the most useful result.">
        {options.length < 2 ? <EmptyState title="Not enough reports" message="At least two text-based PDF reports are needed." /> : (
          <>
            <div className="grid gap-4 sm:grid-cols-[1fr_1fr_auto] sm:items-end">
              <Field label="Report A"><Select value={a} onChange={setA} placeholder="Select report…" options={options.filter((o) => o.value !== b)} /></Field>
              <Field label="Report B"><Select value={b} onChange={setB} placeholder="Select report…" options={options.filter((o) => o.value !== a)} /></Field>
              <Button icon={GitCompare} loading={busy} disabled={!a || !b || a === b} onClick={compare}>Compare Reports</Button>
            </div>
            {mismatch && (
              <p className="mt-3 flex items-center gap-2 rounded-xl bg-amber-50 px-3 py-2 text-xs text-amber-800">
                <AlertTriangle size={14} /> These reports are different types, so there may be few directly comparable values.
              </p>
            )}
          </>
        )}
        <div className="mt-4"><ErrorState error={err} /></div>
      </Card>
      {busy && <AILoading label={`Comparing the two reports with ${ai.model}…`} />}
      {result && !busy && (
        <>
          <div className="grid gap-4 lg:grid-cols-2">
            <ReportPane label="REPORT A" report={result.report_a} tone="bg-sky-100 text-sky-800" />
            <ReportPane label="REPORT B" report={result.report_b} tone="bg-violet-100 text-violet-800" />
          </div>
          <div>
            <p className="mb-3 flex items-center gap-2 font-display text-lg font-bold text-ink-900"><GitCompare size={18} className="text-brand-600" /> AI Comparison</p>
            <AIResult result={result} variant="compare" onOpenDocument={openDoc} />
          </div>
        </>
      )}
    </div>
  );
}
