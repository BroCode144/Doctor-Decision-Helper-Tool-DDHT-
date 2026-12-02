import { useState } from "react";
import { AlertTriangle, CheckCircle2, ClipboardPlus, Clock, Stethoscope, UserRound } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { fmtTime, viewerTimeZone } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Field, Loading, Modal, Select, StatusBadge, inputCls } from "../../components/ui";
import { HeroBanner, Ring, useNow } from "../../components/ui/fancy";
import { SymptomList, VitalsRow } from "../../features/booking/IntakeParts";

const SEVERITY = [{ value: "mild", label: "Mild" }, { value: "moderate", label: "Moderate" }, { value: "severe", label: "Severe" }];
const VITALS = [
  ["systolic_bp", "BP systolic", "mmHg", 1], ["diastolic_bp", "BP diastolic", "mmHg", 1], ["pulse", "Pulse", "/min", 1],
  ["temperature_c", "Temperature", "°C", 0.1], ["spo2", "Oxygen (SpO₂)", "%", 1], ["weight_kg", "Weight", "kg", 0.1],
  ["height_cm", "Height", "cm", 0.1],
];
const EMPTY = { symptoms: "", duration: "", severity: "", red_flags: [], ...Object.fromEntries(VITALS.map(([k]) => [k, ""])) };
const ENTRY_KEYS = ["symptoms", "duration", "severity"];

/** What reception already saved for this visit, so "Add more" starts from it: the latest description, and the
 * latest value of each measurement (a later reading of one value doesn't hide the others). */
function saved(appt) {
  const out = { ...EMPTY };
  const e = appt.entries[appt.entries.length - 1];
  if (e) {
    out.symptoms = e.text.startsWith("(no description") ? "" : e.text;
    out.duration = e.duration || "";
    out.severity = e.severity || "";
    out.red_flags = [...new Set(appt.entries.flatMap((x) => x.red_flags.map((r) => r.code)))];
  }
  for (const v of appt.vitals) for (const [k] of VITALS) if (v[k] !== null && v[k] !== undefined) out[k] = String(v[k]);
  return out;
}

/** Front desk / nurse: today's appointments and check-in. No medical records, no booking reasons. */
export default function ReceptionDashboard() {
  const tz = viewerTimeZone();
  const { data, loading, error, reload } = useApi(() => api.get("/reception/appointments", { tz }), [tz], { pollMs: 30_000 });
  const [open, setOpen] = useState(null);
  const now = useNow(15_000);

  const list = data?.appointments || [];
  const waiting = list.filter((a) => !a.checked_in);
  const done = list.filter((a) => a.checked_in);
  const flagged = list.filter((a) => a.entries.some((e) => e.red_flags.length)).length;
  const pct = list.length ? Math.round((done.length / list.length) * 100) : 0;

  const column = (title, rows, tone, emptyText) => (
    <section className="rounded-3xl border border-ink-100 bg-ink-50/60 p-3">
      <header className="mb-3 flex items-center justify-between px-2 pt-1">
        <h2 className="flex items-center gap-2 font-display font-bold text-ink-900"><span className={`h-2.5 w-2.5 rounded-full ${tone}`} />{title}</h2>
        <span className="rounded-full bg-white px-2.5 py-0.5 text-xs font-bold tabular-nums text-ink-700 shadow-sm">{rows.length}</span>
      </header>
      {rows.length === 0 ? <p className="px-2 pb-3 text-sm text-ink-400">{emptyText}</p> : (
        <div className="space-y-3">
          {rows.map((a, i) => {
            const urgent = a.entries.some((e) => e.red_flags.length);
            const soon = !a.checked_in && new Date(a.start_at) - now < 15 * 60_000;
            return (
              <article key={a.id} style={{ "--delay": `${i * 70}ms` }}
                className={`animate-rise-in group rounded-2xl border bg-white p-4 shadow-sm transition hover:-translate-y-0.5 hover:shadow-lg ${urgent ? "border-red-300 ring-2 ring-red-200" : "border-ink-100"}`}>
                <div className="flex items-start justify-between gap-3">
                  <div className="flex items-start gap-3">
                    <span className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-xl transition group-hover:scale-105 ${a.checked_in ? "bg-green-50 text-green-700" : "bg-brand-50 text-brand-700"}`}><UserRound size={20} /></span>
                    <div>
                      <p className="font-display text-lg font-bold text-ink-900">{a.patient.name}</p>
                      <p className="text-sm text-ink-500">{a.patient.id}{a.patient.gender ? ` · ${a.patient.gender}` : ""}</p>
                    </div>
                  </div>
                  {urgent ? <span className="animate-pulse"><StatusBadge variant="danger">Warning sign</StatusBadge></span>
                    : a.checked_in ? <StatusBadge variant="success">Checked in</StatusBadge>
                    : soon ? <StatusBadge variant="warning">Due soon</StatusBadge> : <StatusBadge variant="neutral">Waiting</StatusBadge>}
                </div>
                <p className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-sm text-ink-700">
                  <span className="inline-flex items-center gap-1.5"><Clock size={15} className="text-ink-400" /> {fmtTime(a.start_at)} – {fmtTime(a.end_at)}</span>
                  <span className="inline-flex items-center gap-1.5"><Stethoscope size={15} className="text-ink-400" /> {a.doctor.name}</span>
                </p>
                {(a.entries.length > 0 || a.vitals.length > 0) && (
                  <div className="mt-3 space-y-2">
                    <SymptomList entries={a.entries} />
                    {a.vitals.map((v) => <VitalsRow key={v.id} vitals={v} />)}
                  </div>
                )}
                {a.can_check_in && (
                  <div className="mt-4 flex justify-end border-t border-ink-100 pt-3">
                    <Button icon={ClipboardPlus} onClick={() => setOpen(a)}>{a.checked_in ? "Add more" : "Check in"}</Button>
                  </div>
                )}
              </article>
            );
          })}
        </div>
      )}
    </section>
  );

  return (
    <div className="space-y-5">
      <HeroBanner
        eyebrow={now.toLocaleDateString(undefined, { weekday: "long", day: "numeric", month: "long" })}
        title="Today's check-in"
        subtitle="Record what the patient tells you, any warning signs and the measurements. The doctor sees it straight away."
        chips={[
          { icon: Clock, label: `${waiting.length} waiting` },
          { icon: CheckCircle2, label: `${done.length} checked in` },
          ...(flagged ? [{ icon: AlertTriangle, label: `${flagged} with warning signs` }] : []),
        ]}
        side={
          <div className="flex items-center gap-4 rounded-2xl bg-white/5 p-4 ring-1 ring-white/10">
            <Ring pct={pct} color="#22c55e" label="checked in" />
            <div>
              <p className="font-display text-4xl font-bold tabular-nums">{now.toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" })}</p>
              <p className="text-xs text-white/60">{list.length} appointment{list.length === 1 ? "" : "s"} today</p>
            </div>
          </div>
        }
      />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && list.length === 0 && <Card><EmptyState title="No appointments today" icon={Clock} /></Card>}
      {list.length > 0 && (
        <div className="grid gap-4 lg:grid-cols-2">
          {column("Waiting", waiting, "bg-amber-400", "Everyone is checked in.")}
          {column("Checked in", done, "bg-green-500", "No one checked in yet.")}
        </div>
      )}
      {open && <CheckInForm appt={open} flags={data.red_flags} tz={tz} onClose={() => setOpen(null)} onSaved={() => { setOpen(null); reload(); }} />}
    </div>
  );
}

function CheckInForm({ appt, flags, tz, onClose, onSaved }) {
  const { showToast } = useToast();
  const before = saved(appt);
  const [f, setF] = useState(before);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [urgent, setUrgent] = useState(null);
  const set = (k) => (v) => setF((s) => ({ ...s, [k]: v }));
  const toggleFlag = (code) => setF((s) => ({ ...s, red_flags: s.red_flags.includes(code) ? s.red_flags.filter((c) => c !== code) : [...s.red_flags, code] }));

  const save = async () => {
    setErr("");
    const entryChanged = ENTRY_KEYS.some((k) => f[k].trim() !== before[k].trim())
      || f.red_flags.length !== before.red_flags.length || f.red_flags.some((c) => !before.red_flags.includes(c));
    const vitalsChanged = VITALS.some(([k]) => f[k] !== before[k]);
    // Only what changed is saved (as a new, timed entry); what was saved before stays as it is.
    const body = entryChanged
      ? { symptoms: f.symptoms.trim() || null, duration: f.duration.trim() || null, severity: f.severity || null,
        red_flags: f.red_flags.filter((c) => !before.red_flags.includes(c)) } // already-alerted signs aren't sent again
      : { red_flags: [] };
    if (vitalsChanged) for (const [k] of VITALS) if (f[k] !== "") body[k] = Number(f[k]);
    if (!body.symptoms && !body.red_flags.length && !VITALS.some(([k]) => body[k] !== undefined)) {
      setErr(appt.checked_in ? "Nothing has changed. Change or add something first." : "Enter the symptoms, a warning sign or at least one measurement.");
      return;
    }
    setBusy(true);
    try {
      const res = await api.post(`/reception/appointments/${appt.id}/check-in?tz=${encodeURIComponent(tz)}`, body);
      if (res.urgent.length) setUrgent(res.urgent);
      else { showToast(`${appt.patient.name} is checked in.`, "success"); onSaved(); }
    } catch (e) {
      setErr(e.message);
    } finally {
      setBusy(false);
    }
  };

  if (urgent) {
    return (
      <Modal open onClose={onSaved} size="sm" title="Get the doctor or nurse now"
        footer={<Button onClick={onSaved} icon={CheckCircle2}>Done, the doctor knows</Button>}>
        <div className="flex gap-3 text-sm text-red-800">
          <AlertTriangle size={22} className="shrink-0 text-red-600" />
          <div>
            <p>Saved. {appt.doctor.name} has been notified, but please tell the doctor or nurse in person <strong>right away</strong>:</p>
            <ul className="mt-2 list-disc pl-4 font-semibold">{urgent.map((u) => <li key={u}>{u}</li>)}</ul>
          </div>
        </div>
      </Modal>
    );
  }

  return (
    <Modal open onClose={onClose} title={`${appt.checked_in ? "Update check-in" : "Check in"}: ${appt.patient.name}`} size="lg"
      footer={<><Button variant="secondary" onClick={onClose}>Cancel</Button><Button loading={busy} onClick={save}>{appt.checked_in ? "Save changes" : "Save check-in"}</Button></>}>
      <div className="space-y-4">
        {appt.checked_in && (
          <p className="rounded-lg bg-sky-50 px-3 py-2 text-sm text-sky-900">What you saved earlier is filled in below. Change or add anything; only the changes are saved, with the time, and the earlier record is kept.</p>
        )}
        <Field label="What brings the patient in?" hint="Write the patient's own words. Don't interpret or diagnose.">
          <textarea value={f.symptoms} onChange={(e) => set("symptoms")(e.target.value)} rows={3} maxLength={1000}
            placeholder="e.g. Fever and body pain for 3 days, headache behind the eyes" className={`${inputCls} resize-none`} />
        </Field>
        <div className="grid gap-3 sm:grid-cols-2">
          <Field label="For how long?"><input value={f.duration} onChange={(e) => set("duration")(e.target.value)} maxLength={100} placeholder="e.g. 3 days" className={inputCls} /></Field>
          <Field label="How bad, in the patient's words?"><Select value={f.severity} onChange={set("severity")} options={SEVERITY} placeholder="Not asked" /></Field>
        </div>
        <fieldset>
          <legend className="mb-1.5 text-sm font-semibold text-red-700">Warning signs (tick any that apply)</legend>
          <div className="grid gap-1.5 sm:grid-cols-2">
            {Object.entries(flags).map(([code, label]) => (
              <label key={code} className={`flex cursor-pointer items-start gap-2 rounded-lg border p-2 text-sm ${f.red_flags.includes(code) ? "border-red-300 bg-red-50 text-red-800" : "border-ink-100 text-ink-700"}`}>
                <input type="checkbox" className="mt-0.5" checked={f.red_flags.includes(code)} onChange={() => toggleFlag(code)} />{label}
              </label>
            ))}
          </div>
        </fieldset>
        <fieldset>
          <legend className="mb-1.5 text-sm font-semibold text-ink-700">Measurements (only what you measured)</legend>
          <div className="grid gap-3 sm:grid-cols-4">
            {VITALS.map(([k, label, unit, step]) => (
              <Field key={k} label={label}>
                <div className="flex items-center gap-1.5">
                  <input type="number" inputMode="decimal" step={step} value={f[k]} onChange={(e) => set(k)(e.target.value)} className={inputCls} />
                  <span className="text-xs text-ink-400">{unit}</span>
                </div>
              </Field>
            ))}
          </div>
        </fieldset>
        {err && <p role="alert" className="text-sm font-semibold text-red-700">{err}</p>}
      </div>
    </Modal>
  );
}
