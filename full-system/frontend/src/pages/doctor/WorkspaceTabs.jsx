import { Link, useOutletContext } from "react-router-dom";
import { Sparkles } from "lucide-react";
import { api } from "../../lib/api";
import { formatDate } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AccessDenied, Button, Card, ErrorState, Loading } from "../../components/ui";
import { ConsultationList, DiagnosisList, DocumentsTable, PrescriptionList, RecordsTable, Timeline } from "../../features/records";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import UploadForm from "../../features/records/UploadForm";
import HealthBackground from "../../features/records/HealthBackground";
import LatestFromPatient from "../../features/booking/LatestFromPatient";
import { useDecisionSupportEnabled } from "../../features/decision-support";

/** Loads one authorized resource; a 403 (e.g. consent revoked meanwhile) renders ACCESS DENIED. */
function Resource({ path, title, children, padded = true }) {
  const { patientId } = useOutletContext();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${patientId}${path}`), [patientId, path]);
  if (loading) return <Loading />;
  if (error?.isAccessDenied) return <AccessDenied reason={error.reason} access={error.access} />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  return <Card title={title} padded={padded}>{children(data, reload)}</Card>;
}

export function OverviewTab() {
  const { patientId, profile } = useOutletContext();
  const [viewer, openDoc] = useDocumentViewer();
  const decisionSupport = useDecisionSupportEnabled();
  return (
    <div className="grid gap-6 lg:grid-cols-3">
      {viewer}
      <div className="lg:col-span-3"><LatestFromPatient patientId={patientId} decisionSupport={decisionSupport} /></div>
      <div className="lg:col-span-3"><HealthBackground patientId={patientId} viewerRole="DOCTOR" /></div>
      <Card title="Patient profile">
        <dl className="space-y-2 text-sm">
          {[["Patient ID", profile.id], ["Email", profile.email], ["Phone", profile.phone], ["Date of birth", formatDate(profile.date_of_birth)],
            ["Blood group", profile.blood_group], ["Address", profile.address], ["Emergency contact", profile.emergency_contact]].map(([k, v]) => (
            <div key={k}><dt className="text-xs font-semibold text-ink-400 uppercase">{k}</dt><dd className="text-ink-800">{v || "—"}</dd></div>
          ))}
        </dl>
        <Link to="ai" className="mt-5 block"><Button icon={Sparkles} className="w-full">Generate Patient History Summary</Button></Link>
      </Card>
      <div className="lg:col-span-2">
        <Resource path="/timeline" title="Recent timeline">
          {(events) => <Timeline events={events.slice(0, 6)} onOpenDocument={openDoc} />}
        </Resource>
      </div>
      <p className="text-xs text-ink-400 lg:col-span-3">Viewing {patientId}. Every section is authorized and logged by the server.</p>
    </div>
  );
}

export function HistoryTab() {
  return (
    <div className="space-y-6">
      <Resource path="/consultations" title="Previous consultations">{(d) => <ConsultationList items={d} />}</Resource>
      <Resource path="/diagnoses" title="Recorded diagnoses" padded={false}>{(d) => <DiagnosisList items={d} />}</Resource>
      <Resource path="/prescriptions" title="Recorded prescriptions" padded={false}>{(d) => <PrescriptionList items={d} />}</Resource>
    </div>
  );
}

export function TimelineTab() {
  const [viewer, openDoc] = useDocumentViewer();
  return <>{viewer}<Resource path="/timeline" title="Medical timeline">{(d) => <Timeline events={d} onOpenDocument={openDoc} />}</Resource></>;
}

export function RecordsTab() {
  const [viewer, openDoc] = useDocumentViewer();
  return <>{viewer}<Resource path="/records" title="Medical records" padded={false}>{(d) => <RecordsTable records={d} onView={openDoc} />}</Resource></>;
}

export function DocumentsTab() {
  const [viewer, openDoc] = useDocumentViewer();
  return <>{viewer}<Resource path="/documents" title="Documents" padded={false}>{(d, reload) => <DocumentsTable documents={d} onView={openDoc} onDeleted={reload} />}</Resource></>;
}

export const DiagnosesTab = () => <Resource path="/diagnoses" title="Diagnoses" padded={false}>{(d) => <DiagnosisList items={d} />}</Resource>;
export const PrescriptionsTab = () => <Resource path="/prescriptions" title="Prescriptions" padded={false}>{(d) => <PrescriptionList items={d} />}</Resource>;
export const ConsultationsTab = () => <Resource path="/consultations" title="Consultations">{(d) => <ConsultationList items={d} />}</Resource>;

export function UploadTab() {
  const { patientId, profile } = useOutletContext();
  return (
    <Card title={`Upload a document for ${profile.name}`} subtitle="The server re-checks the patient's consent before accepting the file.">
      <UploadForm mode="doctor" patientId={patientId} />
    </Card>
  );
}
