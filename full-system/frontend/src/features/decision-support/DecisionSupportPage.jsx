import { useMemo, useState } from "react";
import { useOutletContext } from "react-router-dom";
import { ClipboardCheck, ShieldCheck } from "lucide-react";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import { AccessDenied, Card, EmptyState, ErrorState, Loading } from "../../components/ui";
import { Disclosure, Notice } from "./parts";
import InputsForm from "./InputsForm";
import ScoreCards from "./ScoreCards";
import SymptomsPanel from "./SymptomsPanel";
import ConditionsPanel from "./ConditionsPanel";
import AiSummary from "./AiSummary";
import { Findings, MedicationSafety, RecordOverview, Trends } from "./Evidence";

const EMPTY = { group: "", smoker: "", systolic_bp: "", creatinine_mg_dl: "", bp_treated: "", diabetes: "", sex: "", pregnant: "",
  chest_pain_type: "", resting_ecg: "", fasting_sugar_over_120: "", max_heart_rate: "", exercise_angina: "", st_depression: "",
  st_slope: "", fluoroscopy_vessels: "", thallium: "" };
const yn = (v) => (v === "yes" ? true : v === "no" ? false : null);

function toInputs(d, proposed) {
  const out = {};
  if (d.group) out.group = d.group;
  if (d.sex) out.sex = d.sex;
  for (const k of ["smoker", "bp_treated", "diabetes", "pregnant", "fasting_sugar_over_120", "exercise_angina"]) if (yn(d[k]) !== null) out[k] = yn(d[k]);
  for (const k of ["systolic_bp", "creatinine_mg_dl", "max_heart_rate", "st_depression", "chest_pain_type", "resting_ecg", "st_slope",
    "fluoroscopy_vessels", "thallium"]) if (d[k] !== "" && !Number.isNaN(Number(d[k]))) out[k] = Number(d[k]);
  if (proposed.length) out.proposed_medications = proposed;
  return out;
}

export default function DecisionSupportPage() {
  const { patientId } = useOutletContext();
  const [viewer, openDoc] = useDocumentViewer();
  const status = useApi(() => api.get("/decision-support/status"), []);
  const [draft, setDraft] = useState(EMPTY);
  const [proposed, setProposed] = useState([]);
  const [applied, setApplied] = useState({});
  const key = JSON.stringify(applied);
  const { data, loading, error, reload } = useApi(() => api.post(`/decision-support/patients/${patientId}/analyze`, applied), [patientId, key]);

  const missing = useMemo(() => new Set((data?.scores || []).flatMap((s) => s.missing.filter((m) => m.type !== "info").map((m) => m.name))), [data]);
  const apply = (nextProposed = proposed) => setApplied(toInputs(draft, nextProposed));
  const setProposedText = (text) => {
    const list = text.split(",").map((t) => t.trim()).filter(Boolean).slice(0, 10);
    setProposed(list);
    setApplied(toInputs(draft, list));
  };

  if (status.error?.status === 404) {
    return <Card><EmptyState title="Decision support is switched off" message="The administrator has turned this module off on this server." /></Card>;
  }
  if (error?.isAccessDenied) return <AccessDenied reason={error.reason} access={error.access} />;
  if (loading && !data) return <Loading label="Reading the patient's reports and running the formulas…" />;
  if (error && !data) return <ErrorState error={error} onRetry={reload} />;

  const recalculating = loading && !!data;
  return (
    <div className="space-y-5">
      {viewer}
      <div className="flex flex-wrap items-center justify-end gap-2">
        <p className="flex items-center gap-1.5 text-xs text-ink-500"><ShieldCheck size={14} className="text-brand-600" /> Supports your judgement. Not a diagnosis or a treatment recommendation.</p>
      </div>
      <ErrorState error={error} onRetry={reload} />

      {/* In the order a doctor works through a visit: why the patient came (symptoms, warning signs, vitals), what is
          abnormal in the reports, the few values still needed, then the scores those values feed, what it could be,
          the medicine check, and last the AI recap of everything above (it is rewritten after Recalculate). */}
      <SymptomsPanel patientId={patientId} onChanged={reload} />
      <Findings findings={data.findings} onOpenDocument={openDoc} />
      <InputsForm draft={draft} setDraft={setDraft} onApply={() => apply()} busy={recalculating} missing={missing} data={data} />
      <ScoreCards scores={data.scores} onOpenDocument={openDoc} missingHighlight={missing} />
      <ConditionsPanel patientId={patientId} inputs={applied} scores={data.scores} />
      <MedicationSafety data={data.medication_safety} proposed={proposed} onProposedChange={setProposedText} busy={recalculating} />
      <AiSummary inputs={applied} />
      <Trends trends={data.trends} />
      <RecordOverview panels={data.panels} followUp={data.follow_up} unread={data.data_used.unread_documents} />

      <Disclosure title="About this page">
        <p>Values are read from this patient&apos;s own reports, each linked to its document. Scores use published formulas; every card shows its inputs, source and limits.</p>
        <p className="mt-2">{data.disclaimer}</p>
        <p className="mt-2">Read {data.data_used.values_read} values from {data.data_used.documents} documents. The Pooled Cohort Equations are known to overestimate risk in some modern populations; newer equations exist and a clinic should decide which to use. The medicine check does not use the allergy list (it is shown at the top of the patient's page); kidney or liver dose adjustment is not covered.</p>
      </Disclosure>
      <Notice icon={ClipboardCheck}>Every use of this page is recorded in the access log, like any other view of this patient&apos;s records.</Notice>
    </div>
  );
}
