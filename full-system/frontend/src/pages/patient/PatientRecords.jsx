import { useMemo, useState } from "react";
import { useAuth, useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { RECORD_TYPES } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { Button, Card, ErrorState, Loading, PageHeader, SearchInput, Select, Tabs } from "../../components/ui";
import { ConsultationList, DiagnosisList, PrescriptionList, RecordsTable, TestReportList } from "../../features/records";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import DeleteUploadButton from "../../features/records/DeleteUploadButton";

export default function PatientRecords() {
  const { user } = useAuth();
  const { showToast } = useToast();
  const pid = user.patient_id;
  const [tab, setTab] = useState("records");
  const [type, setType] = useState("");
  const [q, setQ] = useState("");
  const [viewer, openDoc] = useDocumentViewer();
  const { data, loading, error, reload } = useApi(async () => {
    const [records, diagnoses, prescriptions, consultations] = await Promise.all([
      api.get(`/patients/${pid}/records`), api.get(`/patients/${pid}/diagnoses`),
      api.get(`/patients/${pid}/prescriptions`), api.get(`/patients/${pid}/consultations`),
    ]);
    return { records, diagnoses, prescriptions, consultations };
  }, [pid]);

  const records = useMemo(() => (data?.records || []).filter((r) =>
    (!type || r.record_type === type) && (!q || `${r.title} ${r.description} ${r.id}`.toLowerCase().includes(q.toLowerCase()))), [data, type, q]);

  const setStatus = async (r, status) => {
    try {
      await api.patch(`/patients/${pid}/records/${r.id}/status`, { status });
      showToast(`Record ${r.id} marked ${status.toLowerCase()}.`, "success");
      reload();
    } catch (e) {
      showToast(e.message, "error");
    }
  };

  const actions = (r) => (
    <>
      {r.status !== "RESTRICTED" && <Button size="sm" variant="ghost" onClick={() => setStatus(r, "RESTRICTED")} title="Hide from doctors and AI">Restrict</Button>}
      {r.status !== "ACTIVE" && <Button size="sm" variant="ghost" onClick={() => setStatus(r, "ACTIVE")}>Set active</Button>}
      {r.upload && (
        <DeleteUploadButton documentId={r.upload.document_id} title={r.title} uploadedByUserId={r.upload.uploaded_by_user_id}
          deletableUntil={r.upload.deletable_until} onDeleted={reload} />
      )}
    </>
  );

  
  return (
    <div className="space-y-4">
      {viewer}
      <PageHeader title="All health records" subtitle="Everything in your file. You can hide a record from doctors and the AI (Restrict), and undo that any time (Set active). Records are never deleted." />
      <Tabs active={tab} onChange={setTab} tabs={[
        { value: "records", label: "All records" }, { value: "reports", label: "Test reports" }, { value: "diagnoses", label: "Diagnoses" },
        { value: "prescriptions", label: "Medicines" }, { value: "consultations", label: "Visit notes" },
      ]} />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && tab === "records" && (
        <Card padded={false} title="Records" subtitle={`${records.length} shown`} actions={<><SearchInput value={q} onChange={setQ} placeholder="Search records" /><div className="w-44"><Select value={type} onChange={setType} placeholder="All types" options={RECORD_TYPES} /></div></>}>
          <RecordsTable records={records} onView={openDoc} statusActions={actions} />
        </Card>
      )}
      {data && tab === "reports" && <Card padded={false}><TestReportList records={data.records} onView={openDoc} /></Card>}
      {data && tab === "diagnoses" && <Card padded={false}><DiagnosisList items={data.diagnoses} /></Card>}
      {data && tab === "prescriptions" && <Card padded={false}><PrescriptionList items={data.prescriptions} /></Card>}
      {data && tab === "consultations" && <Card><ConsultationList items={data.consultations} /></Card>}
    </div>
  );
}
