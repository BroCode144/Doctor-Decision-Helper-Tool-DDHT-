import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Card, ErrorState, Loading, PageHeader } from "../../components/ui";
import { Timeline } from "../../features/records";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";

export default function PatientTimeline() {
  const { user } = useAuth();
  const [viewer, openDoc] = useDocumentViewer();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${user.patient_id}/timeline`), [user.patient_id]);
  return (
    <div>
      {viewer}
      <PageHeader title="Medical timeline" subtitle="Chronological history: consultations, diagnoses, prescriptions, reports, imaging and uploads." />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && <Card><Timeline events={data} onOpenDocument={openDoc} /></Card>}
    </div>
  );
}
