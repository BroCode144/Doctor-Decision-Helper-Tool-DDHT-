import { Link } from "react-router-dom";
import { BadgeCheck, FileText, FolderOpen, ShieldX, Stethoscope, UploadCloud, UserRound, Users } from "lucide-react";
import { api } from "../../lib/api";
import { formatDateTime } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, EmptyState, ErrorState, Loading, PageHeader, StatCard } from "../../components/ui";

function LogList({ rows }) {
  if (!rows.length) return <EmptyState title="No activity yet" />;
  return (
    <ul className="divide-y divide-ink-100 text-sm">
      {rows.map((l) => (
        <li key={l.id} className="flex flex-wrap items-center justify-between gap-2 py-2.5">
          <div>
            <p><span className="font-semibold text-ink-800">{l.user_name || l.user_email}</span> <span className="font-mono text-xs text-ink-500">{l.action}</span></p>
            <p className="text-xs text-ink-500">{l.patient_name ? `${l.patient_name} (${l.patient_id}) · ` : ""}{formatDateTime(l.timestamp)}{l.reason ? ` · ${l.reason}` : ""}</p>
          </div>
          <AutoBadge value={l.result} />
        </li>
      ))}
    </ul>
  );
}

export default function AdminDashboard() {
  const { data: s, loading, error, reload } = useApi(() => api.get("/admin/stats"), []);
  if (loading) return <Loading />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  return (
    <div className="space-y-6">
      <PageHeader title="System overview" subtitle="Administrators manage users, verification and audit — they cannot read patient medical records."
        actions={<Link to="/admin/uploads"><Button icon={UploadCloud}>Upload document</Button></Link>} />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Users" value={s.users} icon={Users} hint={`${s.active_users} active`} />
        <StatCard label="Patients" value={s.patients} icon={UserRound} tone="sky" />
        <StatCard label="Doctors" value={s.doctors} icon={Stethoscope} tone="ink" hint={`${s.pending_doctors} pending verification`} />
        <StatCard label="Verified doctors" value={s.verified_doctors} icon={BadgeCheck} />
        <StatCard label="Medical records" value={s.records} icon={FileText} tone="ink" />
        <StatCard label="Documents" value={s.documents} icon={FolderOpen} tone="sky"
          hint={Object.entries(s.uploads_by_role).map(([k, v]) => `${k.toLowerCase()}: ${v}`).join(" · ")} />
        <StatCard label="Access granted (24h)" value={s.access_granted_24h} icon={BadgeCheck} />
        <StatCard label="Access denied (24h)" value={s.access_denied_24h} icon={ShieldX} tone="rose" />
      </div>
      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="Recent access activity" actions={<Link to="/admin/access-history" className="text-sm font-semibold text-brand-700">All logs</Link>}><LogList rows={s.recent_access} /></Card>
        <Card title="Upload activity" actions={<Link to="/admin/uploads" className="text-sm font-semibold text-brand-700">All uploads</Link>}><LogList rows={s.recent_uploads} /></Card>
      </div>
    </div>
  );
}
