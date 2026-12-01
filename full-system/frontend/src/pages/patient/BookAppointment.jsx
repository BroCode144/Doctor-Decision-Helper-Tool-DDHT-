import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { ArrowLeft, ArrowRight, CalendarCheck, Info, Stethoscope } from "lucide-react";
import { api } from "../../lib/api";
import { fmtSlot } from "../../lib/time";
import { initials } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Loading, PageHeader, SearchInput } from "../../components/ui";
import SlotPicker from "../../features/appointments/SlotPicker";

export default function BookAppointment() {
  const navigate = useNavigate();
  const { state } = useLocation();
  const doctors = useApi(() => api.get("/doctors"), []);
  const [q, setQ] = useState("");
  const [picked, setPicked] = useState(null);
  const [dropBack, setDropBack] = useState(false);
  const [slot, setSlot] = useState(null);

  // coming back from step 3 ("Change the time") reopens the same doctor
  const back = !dropBack && state?.doctorId ? (doctors.data || []).find((d) => d.id === state.doctorId) : null;
  const doctor = picked || back || null;
  const setDoctor = (d) => { setPicked(d); setDropBack(true); };

  const list = (doctors.data || []).filter((d) => !q || `${d.name} ${d.specialization} ${d.hospital}`.toLowerCase().includes(q.toLowerCase()));
  const next = () => navigate("/patient/appointments/book/details", { state: { doctor, slot } });

  if (!doctor) {
    return (
      <div className="space-y-5">
        <PageHeader title="Book an online consultation" subtitle="Step 1 of 3 · Choose a doctor" />
        <div className="flex items-start gap-2 rounded-2xl border border-sky-200 bg-sky-50 px-4 py-3 text-sm text-sky-900">
          <Info size={18} className="mt-0.5 shrink-0" />
          Booking does not share your medical records. A doctor sees your records only if you allow it (when booking, or later under Doctor access).
        </div>
        <SearchInput value={q} onChange={setQ} placeholder="Search by name, specialty or hospital" />
        {doctors.loading && <Loading />}
        <ErrorState error={doctors.error} onRetry={doctors.reload} />
        {doctors.data && list.length === 0 && <Card><EmptyState icon={Stethoscope} title="No doctors found" /></Card>}
        <div className="grid gap-4 md:grid-cols-2">
          {list.map((d) => (
            <Card key={d.id}>
              <div className="flex items-start gap-3">
                <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-brand-50 font-bold text-brand-700">{initials(d.name)}</span>
                <div className="min-w-0 flex-1">
                  <p className="font-display text-lg font-bold text-ink-900">{d.name}</p>
                  <p className="text-sm text-ink-500">{d.specialization}</p>
                  <p className="text-xs text-ink-400">{d.hospital || "Online"}</p>
                </div>
              </div>
              <div className="mt-4 flex items-center justify-between gap-2">
                <span className={`text-xs font-semibold ${d.bookable ? "text-green-700" : "text-ink-400"}`}>{d.bookable ? "Taking online appointments" : "No availability set yet"}</span>
                <Button size="sm" icon={CalendarCheck} disabled={!d.bookable} onClick={() => { setDoctor(d); setSlot(null); }}>See times</Button>
              </div>
            </Card>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-5">
      <button type="button" onClick={() => setDoctor(null)} className="inline-flex items-center gap-1 text-sm font-semibold text-ink-500 hover:text-ink-800">
        <ArrowLeft size={16} /> Choose a different doctor
      </button>
      <PageHeader title={`Book with ${doctor.name}`} subtitle={`Step 2 of 3 · ${doctor.specialization}${doctor.hospital ? ` · ${doctor.hospital}` : ""}`} />
      {/* minmax(0,1fr) lets the left column shrink, so the long row of days scrolls inside its own box
          instead of pushing "Your booking" and the Continue button off the screen */}
      <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1fr)_300px]">
        <Card title="Pick a time" className="min-w-0"><SlotPicker doctorId={doctor.id} selected={slot} onSelect={setSlot} /></Card>
        <Card title="Your booking" className="lg:sticky lg:top-4">
          <div className="space-y-4">
            <div className="rounded-xl bg-ink-50 p-3 text-sm">
              <p className="font-semibold text-ink-900">{doctor.name}</p>
              <p className={slot ? "text-ink-700" : "text-ink-400"}>{slot ? fmtSlot(slot.start_at, slot.end_at) : "No time selected yet"}</p>
              {doctor.hospital && <p className="text-xs text-ink-500">{doctor.hospital}</p>}
            </div>
            <Button className="w-full" icon={ArrowRight} disabled={!slot} onClick={next}>Continue</Button>
            <p className="text-xs text-ink-500">Next: describe your symptoms and answer a few short health questions (about a minute).</p>
          </div>
        </Card>
      </div>
    </div>
  );
}
