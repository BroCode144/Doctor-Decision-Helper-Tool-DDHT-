import { useState } from "react";
import { BadgeCheck, XCircle } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDate } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, EmptyState, ErrorState, Field, Loading, Modal, PageHeader, Tabs, inputCls } from "../../components/ui";

export default function AdminVerification() {
  const { showToast } = useToast();
  const [status, setStatus] = useState("PENDING");
  const [target, setTarget] = useState(null);
  const [notes, setNotes] = useState("");
  const [busy, setBusy] = useState(false);
  const { data, loading, error, reload } = useApi(() => api.get("/admin/doctors", { status: status || undefined }), [status]);

  const decide = async () => {
    setBusy(true);
    try {
      await api.post(`/admin/doctors/${target.doctor.id}/verify`, { status: target.decision, notes: notes || null });
      showToast(`${target.doctor.name} marked ${target.decision.toLowerCase()}.`, "success");
      setTarget(null);
      setNotes("");
      reload();
    } catch (e) {
      showToast(e.message, "error");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="space-y-4">
      <PageHeader title="Doctor verification" subtitle="Unverified doctors cannot access any patient records, even with the patient's consent." />
      <Tabs active={status} onChange={setStatus} tabs={[{ value: "PENDING", label: "Pending" }, { value: "VERIFIED", label: "Verified" }, { value: "REJECTED", label: "Rejected" }, { value: "", label: "All" }]} />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data?.length === 0 && <Card><EmptyState title="No doctors in this list" /></Card>}
      <div className="grid gap-4 md:grid-cols-2">
        {data?.map((d) => (
          <Card key={d.id}>
            <div className="flex items-start justify-between gap-2">
              <div>
                <p className="font-display text-lg font-bold text-ink-900">{d.name}</p>
                <p className="text-sm text-ink-500">{d.specialization} · {d.hospital?.name || "No hospital"}</p>
                <p className="text-xs text-ink-400">{d.id} · License {d.license_number} · Registered {formatDate(d.registered_at)}</p>
              </div>
              <AutoBadge value={d.verification_status} />
            </div>
            <div className="mt-4 flex justify-end gap-2">
              {d.verification_status !== "REJECTED" && <Button variant="secondary" size="sm" icon={XCircle} onClick={() => setTarget({ doctor: d, decision: "REJECTED" })}>Reject</Button>}
              {d.verification_status !== "VERIFIED" && <Button size="sm" icon={BadgeCheck} onClick={() => setTarget({ doctor: d, decision: "VERIFIED" })}>Verify</Button>}
            </div>
          </Card>
        ))}
      </div>
      <Modal open={!!target} onClose={() => setTarget(null)} size="sm" title={`${target?.decision === "VERIFIED" ? "Verify" : "Reject"} ${target?.doctor.name}?`}
        footer={<><Button variant="secondary" onClick={() => setTarget(null)}>Cancel</Button><Button loading={busy} variant={target?.decision === "VERIFIED" ? "primary" : "danger"} onClick={decide}>Confirm</Button></>}>
        <Field label="Notes (audit log)"><textarea className={inputCls} rows={3} value={notes} onChange={(e) => setNotes(e.target.value)} placeholder="e.g. License verified with medical council" /></Field>
      </Modal>
    </div>
  );
}
