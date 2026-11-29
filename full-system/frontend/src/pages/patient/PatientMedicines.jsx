import { Info, Pill } from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Card, EmptyState, ErrorState, Loading, PageHeader } from "../../components/ui";
import { MedicineRow, PrescriptionList } from "../../features/records";


export default function PatientMedicines() {
  const { user } = useAuth();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${user.patient_id}/prescriptions`), [user.patient_id]);
  const current = (data || []).filter((m) => m.status === "Active");

  return (
    <div className="space-y-5">
      <PageHeader title="Medicines" subtitle="What you're taking now, and every prescription your doctors have written." />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && (
        <>
          <Card title="Taking now" subtitle={current.length ? `${current.length} medicine${current.length === 1 ? "" : "s"}` : undefined}>
            {current.length === 0 ? (
              <EmptyState icon={Pill} title="No current medicines" message="Medicines marked as active by your doctor appear here." />
            ) : (
              <ul className="-my-3 divide-y divide-ink-100">
                {current.map((m) => <MedicineRow key={m.id} m={m} note={`Prescribed by ${m.doctor?.name || "—"}`} />)}
              </ul>
            )}
          </Card>
          <Card title="Prescription history" subtitle="Grouped by visit, newest first" padded={false}>
            <PrescriptionList items={data} />
          </Card>
          <p className="flex items-start gap-2 text-xs text-ink-500">
            <Info size={14} className="mt-0.5 shrink-0" />
            Don&apos;t stop or change a medicine without talking to your doctor.
          </p>
        </>
      )}
    </div>
  );
}


