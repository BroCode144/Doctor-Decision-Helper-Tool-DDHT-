import { Link } from "react-router-dom";
import { AlertTriangle, CalendarClock, ChevronRight, History, Search, ShieldCheck, ShieldX, Stethoscope, Users } from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDateTime } from "../../lib/format";
import { APPOINTMENT_STATUS, fmtTime, localDayKey, relative } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Button, Card, EmptyState, ErrorState, Loading, StatusBadge } from "../../components/ui";
import { Donut, HeroBanner, LiveStat, greeting, useNow } from "../../components/ui/fancy";
import UpcomingAppointmentsCard from "../../features/appointments/UpcomingAppointmentsCard";

const initials = (name) => name.replace(/^Dr\.?\s*/i, "").split(" ").map((w) => w[0]).slice(0, 2).join("").toUpperCase();
const AVATAR = ["bg-brand-100 text-brand-800", "bg-sky-100 text-sky-800", "bg-amber-100 text-amber-800", "bg-violet-100 text-violet-800", "bg-green-100 text-green-800"];

/** Today's appointments on a vertical time line, with a red "now" marker. */
function TodayTimeline({ list, now }) {
  if (!list.length) return <EmptyState icon={CalendarClock} title="No appointments today" message="Enjoy the quiet, or check upcoming days below." />;
  return (
    <ol className="relative ml-3 border-l-2 border-ink-100">
      {list.map((a, i) => {
        const st = APPOINTMENT_STATUS[a.status] || { label: a.status, variant: "neutral" };
        const past = new Date(a.end_at) < now;
        const live = new Date(a.start_at) <= now && !past;
        return (
          <li key={a.id} style={{ "--delay": `${i * 80}ms` }} className="animate-rise-in relative pb-5 pl-6 last:pb-0">
            <span className={`absolute -left-[9px] top-1 h-4 w-4 rounded-full border-2 border-white ${live ? "bg-brand-600 ring-4 ring-brand-200 animate-pulse" : past ? "bg-ink-300" : "bg-sky-500"}`} />
            <Link to={`/doctor/appointments?focus=${a.id}`}
              className={`group flex flex-wrap items-center justify-between gap-2 rounded-xl border p-3 transition hover:-translate-y-0.5 hover:shadow-md ${live ? "border-brand-200 bg-brand-50" : "border-ink-100 bg-white"} ${past ? "opacity-60" : ""}`}>
              <div>
                <p className="text-xs font-semibold text-ink-500">{fmtTime(a.start_at)} – {fmtTime(a.end_at)} {live && <span className="ml-1 text-brand-700">· now</span>}</p>
                <p className="font-semibold text-ink-900 group-hover:text-brand-700">{a.patient.name}</p>
              </div>
              <StatusBadge variant={st.variant}>{st.label}</StatusBadge>
            </Link>
          </li>
        );
      })}
    </ol>
  );
}

export default function DoctorDashboard() {
  const { user, refresh } = useAuth();
  const now = useNow();
  const { data, loading, error, reload } = useApi(async () => {
    const [patients, logs, appts] = await Promise.all([
      api.get("/patients"), api.get("/access-logs", { limit: 8 }), api.get("/appointments", { scope: "upcoming" }), refresh(),
    ]);
    return { patients, logs, appts };
  }, []);
  const verified = user.doctor?.verification_status === "VERIFIED";

  if (loading) return <Loading />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  const granted = data.patients.filter((p) => p.access.granted);
  const todayKey = localDayKey(now.toISOString());
  const today = (data.appts || []).filter((a) => localDayKey(a.start_at) === todayKey && a.status !== "CANCELLED")
    .sort((a, b) => a.start_at.localeCompare(b.start_at));
  const next = (data.appts || []).filter((a) => new Date(a.start_at) > now && a.status !== "CANCELLED").sort((a, b) => a.start_at.localeCompare(b.start_at))[0];
  const requests = (data.appts || []).filter((a) => a.status === "REQUESTED").length;
  // No visits today: show the nearest clinic day instead (clearly labelled), so the schedule is never just empty.
  const live = (data.appts || []).filter((a) => a.status !== "CANCELLED");
  const days = [...new Set(live.map((a) => localDayKey(a.start_at)))].sort();
  const shownDay = today.length ? todayKey : days.find((d) => d > todayKey) || days[days.length - 1];
  const shown = today.length ? today : live.filter((a) => localDayKey(a.start_at) === shownDay).sort((a, b) => a.start_at.localeCompare(b.start_at));
  const shownLabel = shown.length ? new Date(shown[0].start_at).toLocaleDateString(undefined, { weekday: "long", day: "numeric", month: "short" }) : "";

  return (
    <div className="space-y-6">
      <HeroBanner
        eyebrow={now.toLocaleDateString(undefined, { weekday: "long", day: "numeric", month: "long" })}
        title={`${greeting(now)}, ${user.full_name}`}
        subtitle={[user.doctor?.specialization, user.doctor?.hospital?.name, user.doctor_id].filter(Boolean).join(" · ")}
        chips={[
          { icon: CalendarClock, label: `${today.length} appointment${today.length === 1 ? "" : "s"} today` },
          ...(next ? [{ icon: Stethoscope, label: `Next: ${next.patient.name} ${relative(next.start_at, now.getTime())}` }] : []),
          ...(requests ? [{ icon: AlertTriangle, label: `${requests} request${requests === 1 ? "" : "s"} waiting` }] : []),
        ]}
        actions={<Link to="/doctor/patients"><Button icon={Search}>Search patients</Button></Link>}
      />
      {!verified && (
        <div role="alert" className="flex items-start gap-3 rounded-2xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-800">
          <AlertTriangle size={18} className="mt-0.5" />
          <p>Your account is <strong>{user.doctor?.verification_status}</strong>. An administrator must verify it before you can access any patient records.</p>
        </div>
      )}
      <div className="grid gap-4 sm:grid-cols-3">
        <LiveStat label="Linked patients" value={data.patients.length} icon={Users} hint="Previous visit or consent on file" to="/doctor/patients" />
        <LiveStat label="Accessible now" value={granted.length} of={data.patients.length} icon={ShieldCheck} tone="green" hint="Patient gave consent" to="/doctor/patients" delay={80} />
        <LiveStat label="Not accessible" value={data.patients.length - granted.length} of={data.patients.length} icon={ShieldX} tone="rose" hint="Needs a visit and consent" delay={160} />
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <Card title={today.length ? "Today's schedule" : `No visits today · showing ${shownLabel || "—"}`} subtitle="Hover a visit, click to open it" className="lg:col-span-2"
          actions={<Link to="/doctor/appointments" className="text-sm font-semibold text-brand-700">All appointments</Link>}>
          <TodayTimeline list={shown} now={now} />
        </Card>
        <Card title="Record access">
          <Donut sub="patients" segments={[
            { label: "Accessible", value: granted.length, color: "#22c55e" },
            { label: "Not accessible", value: data.patients.length - granted.length, color: "var(--color-brand-500)" },
          ]} />
        </Card>
      </div>

      <UpcomingAppointmentsCard role="DOCTOR" />

      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="My patients" subtitle="Access status is computed by the server on every request.">
          {data.patients.length === 0 ? <EmptyState title="No linked patients" /> : (
            <ul className="grid gap-3 sm:grid-cols-2">
              {data.patients.map((p, i) => (
                <li key={p.id} style={{ "--delay": `${i * 60}ms` }} className="animate-rise-in">
                  <Link to={`/doctor/patients/${p.id}`} className="group flex items-center gap-3 rounded-xl border border-ink-100 p-3 transition hover:-translate-y-0.5 hover:border-brand-200 hover:shadow-md">
                    <span className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-full text-sm font-bold ring-2 ${AVATAR[i % AVATAR.length]} ${p.access.granted ? "ring-green-400" : "ring-red-300"}`}>{initials(p.name)}</span>
                    <div className="min-w-0 flex-1">
                      <p className="truncate font-semibold text-ink-800 group-hover:text-brand-700">{p.name}</p>
                      <p className="text-xs text-ink-500">{p.id} · {p.gender}</p>
                    </div>
                    {p.access.granted ? <ShieldCheck size={16} className="text-green-600" /> : <ShieldX size={16} className="text-red-500" />}
                    <ChevronRight size={16} className="text-ink-300 transition group-hover:translate-x-0.5 group-hover:text-brand-600" />
                  </Link>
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
