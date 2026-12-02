import { useState } from "react";
import { CalendarPlus } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDate, todayISO } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, ErrorState, Field, Loading, PageHeader, Select, Table, inputCls } from "../../components/ui";

export default function AdminDoctors() {
  const { showToast } = useToast();
  const { data, loading, error, reload } = useApi(async () => {
    const [doctors, patients, relationships] = await Promise.all([api.get("/admin/doctors"), api.get("/patients"), api.get("/admin/relationships")]);
    return { doctors, patients, relationships };
  }, []);
  const [visit, setVisit] = useState({ doctor_id: "", patient_id: "", visit_date: todayISO() });
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);

  const record = async (e) => {
    e.preventDefault();
    setBusy(true);
    setErr(null);
    try {
      await api.post("/admin/relationships", visit);
      showToast("Visit recorded. The previous-visit condition is now satisfied for this pair.", "success");
      reload();
    } catch (e2) {
      setErr(e2);
    } finally {
      setBusy(false);
    }
  };

  if (loading) return <Loading />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  const name = (list, id) => list.find((x) => x.id === id)?.name || id;

  return (
    <div className="space-y-6">
      <PageHeader title="Doctors & visits" subtitle="Doctor directory and the doctor–patient visit register that drives the previous-visit rule." />
      <Card title="Doctors" padded={false}>
        <Table rows={data.doctors} columns={[
          { key: "name", header: "Doctor", render: (d) => <><p className="font-semibold text-ink-900">{d.name}</p><p className="text-xs text-ink-500">{d.id} · {d.email}</p></> },
          { key: "specialization", header: "Specialization" },
          { key: "hospital", header: "Hospital", render: (d) => d.hospital?.name || "—" },
          { key: "license_number", header: "License" },
          { key: "v", header: "Verification", render: (d) => <AutoBadge value={d.verification_status} /> },
        ]} />
      </Card>
      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="Record a doctor–patient visit" subtitle="E.g. from hospital check-in. Consent is still controlled only by the patient.">
          <form onSubmit={record} className="space-y-4">
            <Field label="Doctor" required><Select value={visit.doctor_id} onChange={(v) => setVisit({ ...visit, doctor_id: v })} placeholder="Select doctor…" options={data.doctors.map((d) => ({ value: d.id, label: `${d.name} (${d.id})` }))} /></Field>
            <Field label="Patient" required><Select value={visit.patient_id} onChange={(v) => setVisit({ ...visit, patient_id: v })} placeholder="Select patient…" options={data.patients.map((p) => ({ value: p.id, label: `${p.name} (${p.id})` }))} /></Field>
            <Field label="Visit date" required><input type="date" className={inputCls} value={visit.visit_date} max={todayISO()} onChange={(e) => setVisit({ ...visit, visit_date: e.target.value })} /></Field>
            <ErrorState error={err} />
            <Button type="submit" icon={CalendarPlus} loading={busy} disabled={!visit.doctor_id || !visit.patient_id}>Record visit</Button>
          </form>
        </Card>
        <Card title="Visit register" padded={false}>
          <Table rowKey="key" rows={data.relationships.map((r) => ({ ...r, key: `${r.doctor_id}-${r.patient_id}` }))} columns={[
            { key: "doctor", header: "Doctor", render: (r) => name(data.doctors, r.doctor_id) },
            { key: "patient", header: "Patient", render: (r) => `${name(data.patients, r.patient_id)} (${r.patient_id})` },
            { key: "visit_count", header: "Visits" },
            { key: "last", header: "Last visit", render: (r) => formatDate(r.last_visit_date) },
          ]} />
        </Card>
      </div>
    </div>
  );
}
