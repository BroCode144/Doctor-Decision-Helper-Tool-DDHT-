import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { Info, UploadCloud } from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, Card, ErrorState, Loading, PageHeader, SearchInput, Tabs } from "../../components/ui";
import { TestReportList } from "../../features/records";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";

const KINDS = [
  { value: "", label: "All" },
  { value: "LAB_REPORT", label: "Blood & lab tests" },
  { value: "IMAGING", label: "Scans & imaging" },
];

export default function PatientTestReports() {
  const { user } = useAuth();
  const [viewer, openDoc] = useDocumentViewer();
  const [kind, setKind] = useState("");
  const [q, setQ] = useState("");
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${user.patient_id}/records`), [user.patient_id]);
  const reports = useMemo(() => (data || []).filter((r) =>
    (!kind || r.record_type === kind) && (!q || `${r.title} ${r.description || ""}`.toLowerCase().includes(q.toLowerCase()))), [data, kind, q]);

  return (
    <div className="space-y-5">
      {viewer}
      <PageHeader title="Test reports" subtitle="Your blood tests, scans and other reports. Tap View report to read the original."
        actions={<Link to="/patient/upload"><Button icon={UploadCloud}>Add a report</Button></Link>} />
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Tabs active={kind} onChange={setKind} tabs={KINDS} />
        <SearchInput value={q} onChange={setQ} placeholder="Search reports" />
      </div>
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && <Card padded={false}><TestReportList records={reports} onView={openDoc} /></Card>}
      <p className="flex items-start gap-2 text-xs text-ink-500">
        <Info size={14} className="mt-0.5 shrink-0" />
        Only doctors you have visited and allowed under Doctor access can see these reports.
      </p>
    </div>
  );
}
