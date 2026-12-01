import { useState } from "react";
import { AlertTriangle, CheckCircle2, ClipboardPlus, Clock, Stethoscope, UserRound } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { fmtTime, viewerTimeZone } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Field, Loading, Modal, PageHeader, Select, StatusBadge, inputCls } from "../../components/ui";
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

  return (
    <div className="space-y-5">
      <PageHeader title="Today's check-in"
        subtitle="Record what the patient tells you, any warning signs and the measurements. The doctor sees it straight away." />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data?.appointments.length === 0 && <Card><EmptyState title="No appointments today" icon={Clock} /></Card>}
      <div className="grid gap-4 lg:grid-cols-2">
        {data?.appointments.map((a) => (
          <Card key={a.id}>
            <div className="flex items-start justify-between gap-3">
              <div className="flex items-start gap-3">
                <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-700"><UserRound size={20} /></span>
                <div>
                  <p className="font-display text-lg font-bold text-ink-900">{a.patient.name}</p>
                  <p className="text-sm text-ink-500">{a.patient.id}{a.patient.gender ? ` · ${a.patient.gender}` : ""}</p>
                </div>
              </div>
              {a.checked_in ? <StatusBadge variant="success">Checked in</StatusBadge> : <StatusBadge variant="neutral">Not checked in</StatusBadge>}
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
          </Card>
        ))}
      </div>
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
