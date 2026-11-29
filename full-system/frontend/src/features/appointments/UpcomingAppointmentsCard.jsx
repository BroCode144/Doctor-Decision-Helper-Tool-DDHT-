import { Link } from "react-router-dom";
import { CalendarClock } from "lucide-react";
import { api } from "../../lib/api";
import { APPOINTMENT_STATUS, fmtSlot } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { Card, EmptyState, StatusBadge } from "../../components/ui";

/** Dashboard summary of the next few appointments. */
export default function UpcomingAppointmentsCard({ role }) {
  const base = role === "DOCTOR" ? "/doctor" : "/patient";
  const { data } = useApi(() => api.get("/appointments", { scope: "upcoming" }), [], { pollMs: 30_000 });
  const list = data || [];
  const pending = list.filter((a) => a.status === "REQUESTED").length;
  return (
    <Card title="Upcoming appointments"
      subtitle={role === "DOCTOR" && pending ? `${pending} request${pending === 1 ? "" : "s"} waiting for you` : undefined}
      actions={<Link className="text-sm font-semibold text-brand-700" to={`${base}/appointments`}>All appointments</Link>}>
      {list.length === 0 ? (
        <EmptyState icon={CalendarClock} title="Nothing scheduled"
          action={role !== "DOCTOR" && <Link className="text-sm font-semibold text-brand-700" to="/patient/appointments/book">Book an online consultation</Link>} />
      ) : (
        <ul className="divide-y divide-ink-100">
          {list.slice(0, 4).map((a) => {
            const st = APPOINTMENT_STATUS[a.status] || { label: a.status, variant: "neutral" };
            return (
              <li key={a.id} className="flex flex-wrap items-center justify-between gap-2 py-2.5">
                <Link to={`${base}/appointments?focus=${a.id}`} className="min-w-0">
                  <p className="font-semibold text-ink-800 hover:text-brand-700">{role === "DOCTOR" ? a.patient.name : a.doctor.name}</p>
                  <p className="text-xs text-ink-500">{fmtSlot(a.start_at, a.end_at)}</p>
                </Link>
                <StatusBadge variant={st.variant}>{st.label}</StatusBadge>
              </li>
            );
          })}
        </ul>
      )}
    </Card>
  );
}
