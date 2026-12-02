import { useState } from "react";
import { Link } from "react-router-dom";
import {
  CalendarClock,
  CalendarPlus,
  ChevronRight,
  Clock,
  Droplet,
  Eye,
  FlaskConical,
  FolderOpen,
  IdCard,
  Phone,
  Pill,
  ShieldCheck,
  Stethoscope,
  UploadCloud,
} from "lucide-react";
import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDate } from "../../lib/format";
import { APPOINTMENT_STATUS, fmtDay, fmtDayLong, fmtTime } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Loading, StatusBadge } from "../../components/ui";
import { MedicineRow, Timeline } from "../../features/records";
import { useDocumentViewer } from "../../hooks/useDocumentViewer";
import { HeroBanner, Ring, greeting } from "../../components/ui/fancy";

function age(dob) {
  if (!dob) return null;
  const d = new Date(`${dob}T00:00:00`);
  const now = new Date();
  let a = now.getFullYear() - d.getFullYear();
  if (now < new Date(now.getFullYear(), d.getMonth(), d.getDate())) a -= 1;
  return a;
}

export default function PatientDashboard() {
  const { user } = useAuth();
  const pid = user.patient_id;
  const [viewer, openDoc] = useDocumentViewer();
  const [today] = useState(() => new Date());
  const { data, loading, error, reload } = useApi(async () => {
    const [profile, records, timeline, documents, consent, prescriptions] = await Promise.all([
      api.get(`/patients/${pid}`),
      api.get(`/patients/${pid}/records`),
      api.get(`/patients/${pid}/timeline`),
      api.get(`/patients/${pid}/documents`),
      api.get(`/patients/${pid}/consent`),
      api.get(`/patients/${pid}/prescriptions`),
    ]);
    return { profile, records, timeline, documents, consent, prescriptions };
  }, [pid]);

  if (loading) return <Loading />;
  if (error) return <ErrorState error={error} onRetry={reload} />;

  const firstName = data.profile.name.split(" ")[0];
  const withAccess = data.consent.filter((c) => c.has_access);
  const medicines = data.prescriptions.filter((m) => m.status === "Active");
  const reports = data.records.filter((r) => ["LAB_REPORT", "IMAGING"].includes(r.record_type));
  const fields = [data.profile.date_of_birth, data.profile.blood_group, data.profile.emergency_contact, data.profile.gender, data.profile.phone];
  const profilePct = Math.round((fields.filter(Boolean).length / fields.length) * 100);

  return (
    <div className="space-y-6">
      {viewer}
      <HeroBanner
        eyebrow={today.toLocaleDateString(undefined, { weekday: "long", day: "numeric", month: "long" })}
        title={`${greeting(today)}, ${firstName}`}
        subtitle="Your records, medicines and visits in one place. You decide which doctors can see them."
        chips={[
          { icon: Pill, label: `${medicines.length} medicine${medicines.length === 1 ? "" : "s"} now` },
          { icon: FlaskConical, label: `${reports.length} test report${reports.length === 1 ? "" : "s"}` },
          { icon: ShieldCheck, label: `${withAccess.length} doctor${withAccess.length === 1 ? "" : "s"} can see your records` },
        ]}
        actions={<>
          <Link to="/patient/appointments/book"><Button icon={CalendarPlus}>Book an appointment</Button></Link>
          <Link to="/patient/upload"><Button variant="secondary" icon={UploadCloud}>Upload a report</Button></Link>
        </>}
        side={
          <Link to="/patient/profile" className="group flex items-center gap-3 rounded-2xl bg-white/5 p-3 ring-1 ring-white/10 transition hover:bg-white/10">
            <Ring pct={profilePct} label="profile" />
            <p className="max-w-[9rem] text-xs text-white/70">{profilePct < 100 ? "Complete your profile so doctors have what they need" : "Your profile is complete"} <span className="text-white group-hover:underline">→</span></p>
          </Link>
        }
      />

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2"><NextVisit /></div>
        <Card title="About you" actions={<Link className="text-sm font-semibold text-brand-700" to="/patient/profile">Edit</Link>}>
          <dl className="space-y-3 text-sm">
            <Fact icon={IdCard} label="Patient ID" value={pid} />
            <Fact icon={Clock} label="Age" value={age(data.profile.date_of_birth) != null ? `${age(data.profile.date_of_birth)} years` : null} />
            <Fact icon={Droplet} label="Blood group" value={data.profile.blood_group} />
            <Fact icon={Phone} label="Emergency contact" value={data.profile.emergency_contact} />
          </dl>
        </Card>
      </div>

      <nav aria-label="Shortcuts" className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Shortcut to="/patient/test-reports" icon={FlaskConical} title="Test reports" detail={`${reports.length} report${reports.length === 1 ? "" : "s"}`} />
        <Shortcut to="/patient/medicines" icon={Pill} title="Medicines" detail={medicines.length ? `${medicines.length} taking now` : "None right now"} />
        <Shortcut to="/patient/documents" icon={FolderOpen} title="My documents" detail={`${data.documents.length} file${data.documents.length === 1 ? "" : "s"}`} />
        <Shortcut to="/patient/consent" icon={ShieldCheck} title="Doctor access" detail={`${withAccess.length} doctor${withAccess.length === 1 ? "" : "s"} allowed`} />
      </nav>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="Medicines you're taking" actions={<Link className="text-sm font-semibold text-brand-700" to="/patient/medicines">All medicines</Link>}>
          {medicines.length === 0 ? <EmptyState icon={Pill} title="No current medicines" /> : (
            <ul className="-my-3 divide-y divide-ink-100">
              {medicines.slice(0, 4).map((m) => <MedicineRow key={m.id} m={m} compact />)}
            </ul>
          )}
        </Card>
        <Card title="Latest test reports" actions={<Link className="text-sm font-semibold text-brand-700" to="/patient/test-reports">All reports</Link>}>
          {reports.length === 0 ? <EmptyState icon={FlaskConical} title="No test reports yet" /> : (
            <ul className="-my-2.5 divide-y divide-ink-100">
              {[...reports].sort((a, b) => b.record_date.localeCompare(a.record_date)).slice(0, 4).map((r) => (
                <li key={r.id} className="flex items-center justify-between gap-3 py-2.5">
                  <div className="min-w-0">
                    <p className="truncate font-semibold text-ink-800">{r.title}</p>
                    <p className="text-xs text-ink-500">{r.record_type_label} · {formatDate(r.record_date)}</p>
                  </div>
                  {r.document_ids?.[0] && <Button size="sm" variant="secondary" icon={Eye} onClick={() => openDoc(r.document_ids[0])}>View</Button>}
                </li>
              ))}
            </ul>
          )}
        </Card>
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <Card title="Who can see your records" className="lg:col-span-1" actions={<Link className="text-sm font-semibold text-brand-700" to="/patient/consent">Manage</Link>}>
          {withAccess.length === 0 ? (
            <p className="text-sm text-ink-600">No doctor can see your records right now.</p>
          ) : (
            <ul className="space-y-3">
              {withAccess.map((c) => (
                <li key={c.doctor.id} className="flex items-start gap-3">
                  <span className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-green-50 text-green-700"><Stethoscope size={16} /></span>
                  <div>
                    <p className="text-sm font-semibold text-ink-800">{c.doctor.name}</p>
                    <p className="text-xs text-ink-500">{c.doctor.specialization}</p>
                  </div>
                </li>
              ))}
            </ul>
          )}
          <p className="mt-4 border-t border-ink-100 pt-3 text-xs text-ink-500">
            A doctor can see your records only with your permission. You can take it back at any time.
          </p>
        </Card>
        <Card title="Recent activity" className="lg:col-span-2" actions={<Link className="text-sm font-semibold text-brand-700" to="/patient/timeline">Full timeline</Link>}>
          <Timeline events={data.timeline.slice(0, 4)} onOpenDocument={openDoc} />
        </Card>
      </div>
    </div>
  );
}

function Fact({ icon: Icon, label, value }) {
  return (
    <div className="flex items-center gap-3">
      <Icon size={16} className="shrink-0 text-ink-400" />
      <dt className="flex-1 text-ink-500">{label}</dt>
      <dd className="text-right font-medium text-ink-800">{value || "—"}</dd>
    </div>
  );
}

function Shortcut({ to, icon: Icon, title, detail }) {
  return (
    <Link to={to} className="animate-rise-in group flex items-center gap-3 rounded-2xl border border-ink-100 bg-white p-4 shadow-sm transition duration-200 hover:-translate-y-1 hover:border-brand-200 hover:bg-brand-50/40 hover:shadow-lg">
      <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-ink-100 text-ink-700 transition-colors group-hover:bg-brand-100 group-hover:text-brand-700 group-hover:scale-110 group-hover:-rotate-6 transition-transform">
        <Icon size={19} />
      </span>
      <span className="min-w-0 flex-1">
        <span className="block font-semibold text-ink-900">{title}</span>
        <span className="block truncate text-xs text-ink-500">{detail}</span>
      </span>
      <ChevronRight size={16} className="text-ink-300 transition group-hover:translate-x-1 group-hover:text-brand-600" />
    </Link>
  );
}

/** The next appointment, front and centre. */
function NextVisit() {
  const { data } = useApi(() => api.get("/appointments", { scope: "upcoming" }), [], { pollMs: 20_000 });
  const [now] = useState(() => Date.now()); // read the clock once, not on every render
  // "upcoming" also returns past visits the doctor has not closed yet (so the doctor can mark them);
  // they are not the patient's *next* visit.
  const list = (data || []).filter((a) => new Date(a.end_at).getTime() > now);
  const next = list[0];

  if (!data) return <Card className="h-full"><Loading /></Card>;
  if (!next) {
    return (
      <Card className="h-full">
        <div className="flex h-full flex-col items-start justify-center gap-3 py-4">
          <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-ink-100 text-ink-500"><CalendarClock size={22} /></span>
          <div>
            <p className="font-display text-lg font-bold text-ink-900">No upcoming visits</p>
            <p className="text-sm text-ink-500">Pick a time with a doctor that suits you.</p>
          </div>
          <Link to="/patient/appointments/book"><Button icon={CalendarPlus}>Book an appointment</Button></Link>
        </div>
      </Card>
    );
  }

  const st = APPOINTMENT_STATUS[next.status] || { label: next.status, variant: "neutral" };
  return (
    <Card className="h-full" title="Your next visit" actions={list.length > 1 && <Link className="text-sm font-semibold text-brand-700" to="/patient/appointments">{list.length - 1} more</Link>}>
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div className="flex items-start gap-4">
          <div className="flex w-16 shrink-0 flex-col items-center rounded-xl border border-ink-200 py-2 text-center">
            <span className="text-[11px] font-semibold text-red-600 uppercase">{new Date(next.start_at).toLocaleDateString(undefined, { month: "short" })}</span>
            <span className="font-display text-2xl leading-none font-bold text-ink-900">{new Date(next.start_at).getDate()}</span>
            <span className="mt-0.5 text-[11px] text-ink-500">{new Date(next.start_at).toLocaleDateString(undefined, { weekday: "short" })}</span>
          </div>
          <div>
            <p className="font-display text-lg font-bold text-ink-900">{next.doctor.name}</p>
            <p className="text-sm text-ink-500">{next.doctor.specialization}</p>
            <p className="mt-2 flex items-center gap-1.5 text-sm text-ink-700"><Clock size={15} className="text-ink-400" /> {fmtDayLong(next.start_at)}, {fmtTime(next.start_at)} – {fmtTime(next.end_at)}</p>
          </div>
        </div>
        <StatusBadge variant={st.variant}>{st.label}</StatusBadge>
      </div>
      <div className="mt-5 flex flex-wrap items-center gap-3 border-t border-ink-100 pt-4">
        <p className="text-sm text-ink-600">
          {next.status === "REQUESTED" ? "Waiting for the doctor to confirm. We'll notify you." : `Confirmed for ${fmtDay(next.start_at)} at ${fmtTime(next.start_at)}.`}
        </p>
        <Link to={`/patient/appointments?focus=${next.id}`} className="ml-auto text-sm font-semibold text-brand-700">Details</Link>
      </div>
    </Card>
  );
}
