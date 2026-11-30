import { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { CalendarDays, CalendarPlus } from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Loading, PageHeader, Tabs } from "../../components/ui";
import AppointmentCard from "../../features/appointments/AppointmentCard";

/** Patient and doctor appointment lists (same page, different actions). */
export default function AppointmentsPage() {
  const { user } = useAuth();
  const isDoctor = user.role === "DOCTOR";
  const [params] = useSearchParams();
  const focus = params.get("focus");
  const [scope, setScope] = useState("upcoming");
  const { data, loading, error, reload } = useApi(() => api.get("/appointments", { scope }), [scope], { pollMs: 20_000 });

  const requests = (data || []).filter((a) => a.status === "REQUESTED");
  const others = isDoctor && scope === "upcoming" ? (data || []).filter((a) => a.status !== "REQUESTED") : data || [];

  return (
    <div className="space-y-5">
      <PageHeader
        title="Appointments"
        subtitle={isDoctor ? "Confirm requests, reschedule or cancel, and mark appointments completed afterwards. Booking does not give you access to a patient's records." : "Your appointments with doctors. You will be notified when the doctor confirms."}
        actions={isDoctor
          ? <Link to="/doctor/availability"><Button variant="secondary" icon={CalendarDays}>Set availability</Button></Link>
          : <Link to="/patient/appointments/book"><Button icon={CalendarPlus}>Book appointment</Button></Link>}
      />
      <Tabs active={scope} onChange={setScope} tabs={[{ value: "upcoming", label: "Upcoming" }, { value: "past", label: "Past & cancelled" }]} />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && isDoctor && scope === "upcoming" && requests.length > 0 && (
        <Card title={`Requests waiting for you (${requests.length})`} subtitle="Confirm, pick another time, or decline.">
          <div className="space-y-3">
            {requests.map((a) => <AppointmentCard key={a.id} appt={a} viewerRole={user.role} onChanged={reload} highlight={a.id === focus} />)}
          </div>
        </Card>
      )}
      {data && others.length === 0 && !(isDoctor && requests.length) && (
        <Card>
          <EmptyState icon={CalendarDays} title={scope === "upcoming" ? "No upcoming appointments" : "No past appointments"}
            message={isDoctor ? "Make sure your weekly availability is set so patients can book." : "Book an online consultation with a verified doctor."}
            action={!isDoctor && scope === "upcoming" && <Link to="/patient/appointments/book"><Button icon={CalendarPlus}>Book appointment</Button></Link>} />
        </Card>
      )}
      {data && others.length > 0 && (
        <div className="space-y-3">
          {isDoctor && scope === "upcoming" && <p className="text-sm font-semibold text-ink-700">Confirmed</p>}
          {others.map((a) => <AppointmentCard key={a.id} appt={a} viewerRole={user.role} onChanged={reload} highlight={a.id === focus} />)}
        </div>
      )}
    </div>
  );
}
