import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Users } from "lucide-react";
import { api } from "../../lib/api";
import { initials } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { Card, EmptyState, ErrorState, Loading, PageHeader, SearchInput, StatusBadge } from "../../components/ui";

export default function DoctorPatients() {
  const [q, setQ] = useState("");
  const [debounced, setDebounced] = useState("");
  useEffect(() => {
    const t = setTimeout(() => setDebounced(q.trim()), 300);
    return () => clearTimeout(t);
  }, [q]);
  const { data, loading, error, reload } = useApi(() => api.get("/patients", { q: debounced.length >= 2 ? debounced : undefined }), [debounced]);

  return (
    <div className="space-y-4">
      <PageHeader title="Patients" subtitle="Search by name or patient ID. Search results show identity only — medical data is available only when access is granted." />
      <SearchInput value={q} onChange={setQ} placeholder="Search e.g. Rahul Sharma or P001" autoFocus />
      <p className="text-xs text-ink-500">{debounced.length >= 2 ? `Results for “${debounced}”` : "Showing patients linked to you (previous visit or consent on file)."}</p>
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && data.length === 0 && <Card><EmptyState title="No patients found" icon={Users} /></Card>}
      <div className="grid gap-4 md:grid-cols-2">
        {data?.map((p) => (
          <Card key={p.id}>
            <div className="flex items-start gap-3">
              <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-brand-100 font-bold text-brand-700">{initials(p.name)}</div>
              <div className="flex-1">
                <p className="font-display text-lg font-bold text-ink-900">{p.name}</p>
                <p className="text-sm text-ink-500">{p.id} · {p.gender || "—"}</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  <StatusBadge variant={p.access.consent ? "success" : "danger"}>Consent: {p.access.consent ? "YES" : "NO"}</StatusBadge>
                  <StatusBadge variant="neutral" icon={false}>Previous visit: {p.access.previous_visit ? "YES" : "NO"}</StatusBadge>
                  {p.consent_request?.status === "PENDING" && <StatusBadge variant="warning">Access requested</StatusBadge>}
                </div>
                <p className={`mt-3 font-display text-sm font-extrabold ${p.access.granted ? "text-green-700" : "text-red-700"}`}>{p.access.granted ? "ACCESS GRANTED" : "ACCESS DENIED"}</p>
                {!p.access.granted && <p className="text-xs text-ink-500">{p.access.reason}</p>}
              </div>
            </div>
            <div className="mt-4 flex justify-end">
              <Link to={`/doctor/patients/${p.id}`} className="rounded-xl bg-brand-600 px-4 py-2 text-sm font-semibold text-white hover:bg-brand-700">
                {p.access.granted || !p.access.doctor_verified || !p.consent_request?.can_request ? "Open patient" : "Open and request access"}
              </Link>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
