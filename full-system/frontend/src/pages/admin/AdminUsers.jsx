import { useState } from "react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDateTime } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, ErrorState, Loading, Modal, PageHeader, SearchInput, Select, StatusBadge, Table } from "../../components/ui";

export default function AdminUsers() {
  const { showToast } = useToast();
  const [role, setRole] = useState("");
  const [q, setQ] = useState("");
  const [confirm, setConfirm] = useState(null);
  const [busy, setBusy] = useState(false);
  const { data, loading, error, reload } = useApi(() => api.get("/admin/users", { role, q }), [role, q]);

  const toggle = async () => {
    setBusy(true);
    try {
      await api.patch(`/admin/users/${confirm.id}/status`, { is_active: !confirm.is_active });
      showToast(`${confirm.full_name} ${confirm.is_active ? "deactivated" : "activated"}.`, "success");
      setConfirm(null);
      reload();
    } catch (e) {
      showToast(e.message, "error");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div>
      <PageHeader title="User management" subtitle="Activate or deactivate accounts. Deactivation immediately ends the user's sessions." />
      <Card padded={false}>
        {/* Search and the role filter on one full-width line above the table. */}
        <div className="grid gap-3 border-b border-ink-100 p-4 sm:grid-cols-[minmax(0,1fr)_220px] sm:[&>label]:max-w-none">
          <SearchInput value={q} onChange={setQ} placeholder="Search name or email" />
          <Select value={role} onChange={setRole} placeholder="All roles" options={["PATIENT", "DOCTOR", "ADMIN"].map((r) => ({ value: r, label: r }))} />
        </div>
        {loading && <Loading />}
        {error && <div className="p-4"><ErrorState error={error} onRetry={reload} /></div>}
        {data && (
          <Table rows={data} columns={[
            { key: "full_name", header: "Name", render: (u) => <><p className="font-semibold text-ink-900">{u.full_name}</p><p className="text-xs text-ink-500">{u.email}</p></> },
            { key: "role", header: "Role", render: (u) => <StatusBadge variant="neutral" icon={false}>{u.role}</StatusBadge> },
            { key: "linked_id", header: "ID" },
            { key: "last_login_at", header: "Last login", render: (u) => <span className="text-xs">{formatDateTime(u.last_login_at)}</span> },
            { key: "status", header: "Status", render: (u) => <AutoBadge value={u.is_active ? "ACTIVE" : "REVOKED"} /> },
            { key: "a", header: "", render: (u) => <Button size="sm" variant={u.is_active ? "secondary" : "primary"} onClick={() => setConfirm(u)}>{u.is_active ? "Deactivate" : "Activate"}</Button> },
          ]} />
        )}
      </Card>
      <Modal open={!!confirm} onClose={() => setConfirm(null)} size="sm" title={confirm?.is_active ? "Deactivate user?" : "Activate user?"}
        footer={<><Button variant="secondary" onClick={() => setConfirm(null)}>Cancel</Button><Button variant={confirm?.is_active ? "danger" : "primary"} loading={busy} onClick={toggle}>Confirm</Button></>}>
        <p className="text-sm text-ink-700">{confirm?.full_name} ({confirm?.email}). This action is recorded in the audit log.</p>
      </Modal>
    </div>
  );
}
