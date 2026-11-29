import { Link } from "react-router-dom";
import { AlertTriangle, History, Search, ShieldCheck, ShieldX, Users } from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDateTime } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, EmptyState, ErrorState, Loading, PageHeader, StatCard, StatusBadge } from "../../components/ui";
import UpcomingAppointmentsCard from "../../features/appointments/UpcomingAppointmentsCard";

export default function DoctorDashboard() {
  const { user, refresh } = useAuth();
  const { data, loading, error, reload } = useApi(async () => {
    // refresh() re-reads the account so a verification done by an admin shows up without re-login.
    const [patients, logs] = await Promise.all([api.get("/patients"), api.get("/access-logs", { limit: 8 }), refresh()]);
    return { patients, logs };
  }, []);
  const verified = user.doctor?.verification_status === "VERIFIED";

  if (loading) return <Loading />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  const granted = data.patients.filter((p) => p.access.granted);

  return (
    <div className="space-y-6">
      <PageHeader title={`Welcome, ${user.full_name}`} subtitle={[user.doctor?.specialization, user.doctor?.hospital?.name, user.doctor_id].filter(Boolean).join(" · ")}
        actions={<Link to="/doctor/patients"><Button icon={Search}>Search patients</Button></Link>} />
      {!verified && (
        <div role="alert" className="flex items-start gap-3 rounded-2xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-800">
          <AlertTriangle size={18} className="mt-0.5" />
          <div>
            <p>Your account is <strong>{user.doctor?.verification_status}</strong>. An administrator must verify it before you can access any patient records.</p>
            <p className="mt-1">To access a patient you then need <strong>both</strong>: a recorded visit (added by an administrator under <em>Doctors &amp; Visits</em>) and the patient&apos;s consent (granted by the patient under <em>Doctor Consent</em>).</p>
          </div>
        </div>
      )}
      <div className="grid gap-4 sm:grid-cols-3">
        <StatCard label="Linked patients" value={data.patients.length} icon={Users} hint="Previous visit or consent on file" />
        <StatCard label="Accessible now" value={granted.length} icon={ShieldCheck} hint="Patient gave consent" />
        <StatCard label="Not accessible" value={data.patients.length - granted.length} icon={ShieldX} tone="rose" />
      </div>
      <UpcomingAppointmentsCard role="DOCTOR" />
      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="My patients" subtitle="Access status is computed by the server on every request.">
          {data.patients.length === 0 ? <EmptyState title="No linked patients" /> : (
            <ul className="divide-y divide-ink-100">
              {data.patients.map((p) => (
                <li key={p.id} className="flex flex-wrap items-center justify-between gap-2 py-3">
                  <div><p className="font-semibold text-ink-800">{p.name}</p><p className="text-xs text-ink-500">{p.id} · {p.gender}</p></div>
                  <div className="flex items-center gap-2">
                    {p.access.granted ? <StatusBadge variant="success">Access granted</StatusBadge> : <StatusBadge variant="danger">Access denied</StatusBadge>}
                    <Link to={`/doctor/patients/${p.id}`} className="text-sm font-semibold text-brand-700 hover:underline">Open</Link>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </Card>
        <Card title="Recent activity" actions={<Link to="/doctor/access-history" className="text-sm font-semibold text-brand-700">All</Link>}>
          {data.logs.length === 0 ? <EmptyState title="No activity yet" icon={History} /> : (
            <ul className="divide-y divide-ink-100 text-sm">
              {data.logs.map((l) => (
                <li key={l.id} className="flex flex-wrap items-center justify-between gap-2 py-2.5">
                  <div><p className="font-mono text-xs font-semibold">{l.action}</p><p className="text-xs text-ink-500">{l.patient_name || "—"} · {formatDateTime(l.timestamp)}</p></div>
                  <AutoBadge value={l.result} />
                </li>
              ))}
            </ul>
          )}
        </Card>
      </div>
    </div>
  );
}
