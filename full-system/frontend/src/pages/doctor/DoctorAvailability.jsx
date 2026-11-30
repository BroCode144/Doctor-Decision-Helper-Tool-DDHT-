import { useState } from "react";
import { CalendarOff, Plus, Save, Trash2 } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDate, todayISO } from "../../lib/format";
import { WEEKDAYS, viewerTimeZone } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Field, Loading, PageHeader, Select, inputCls } from "../../components/ui";

const ZONES = (() => {
  try {
    return Intl.supportedValuesOf("timeZone");
  } catch {
    return ["Asia/Kolkata", "UTC"];
  }
})();

// Browsers list some zones under older names (e.g. Chrome has "Asia/Calcutta", not "Asia/Kolkata").
// Always include the saved/current zone so the dropdown can never silently show a different one.
const zoneOptions = (current) => [...new Set([current, viewerTimeZone(), ...ZONES])].filter(Boolean).map((z) => ({ value: z, label: z }));

const minutes = (t) => { const [h, m] = t.split(":").map(Number); return h * 60 + m; };

function HoursEditor({ initial, onSaved }) {
  const { showToast } = useToast();
  const [tz, setTz] = useState(initial[0]?.timezone || viewerTimeZone());
  const [rows, setRows] = useState(() => initial.map(({ weekday, start_time, end_time, slot_minutes }) => ({ weekday, start_time, end_time, slot_minutes })));
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(null);
  const update = (i, k, v) => setRows((r) => r.map((row, j) => (j === i ? { ...row, [k]: v } : row)));
  const add = () => setRows((r) => [...r, { weekday: 0, start_time: "10:00", end_time: "13:00", slot_minutes: r[r.length - 1]?.slot_minutes || 20 }]);
  const perWeek = rows.reduce((n, r) => n + Math.max(0, Math.floor((minutes(r.end_time) - minutes(r.start_time)) / (Number(r.slot_minutes) || 1))), 0);

  const save = async () => {
    setBusy(true);
    setErr(null);
    try {
      await api.put("/doctors/me/availability", { weekly_hours: rows.map((r) => ({ ...r, weekday: Number(r.weekday), slot_minutes: Number(r.slot_minutes), timezone: tz })) });
      showToast("Availability saved. Patients can now book these times.", "success");
      onSaved();
    } catch (e) {
      setErr(e);
    } finally {
      setBusy(false);
    }
  };

  return (
    <Card title="Weekly hours" subtitle="Patients can book these times, split into appointments of the length you choose. Existing bookings are not affected."
      actions={<Button icon={Save} loading={busy} onClick={save}>Save hours</Button>}>
      <div className="space-y-4">
        <Field label="Your time zone"><Select value={tz} onChange={setTz} options={zoneOptions(tz)} /></Field>
        {rows.length === 0 && <EmptyState title="No weekly hours yet" message="Add the days and times you take online appointments." />}
        {rows.map((r, i) => (
          <div key={i} className="grid grid-cols-2 items-end gap-3 rounded-xl border border-ink-100 p-3 sm:grid-cols-[1.4fr_1fr_1fr_1fr_auto]">
            <Field label="Day"><Select value={String(r.weekday)} onChange={(v) => update(i, "weekday", Number(v))} options={WEEKDAYS.map((d, n) => ({ value: String(n), label: d }))} /></Field>
            <Field label="From"><input type="time" className={inputCls} value={r.start_time} onChange={(e) => update(i, "start_time", e.target.value)} /></Field>
            <Field label="Until"><input type="time" className={inputCls} value={r.end_time} onChange={(e) => update(i, "end_time", e.target.value)} /></Field>
            <Field label="Minutes each"><input type="number" min={5} max={180} className={inputCls} value={r.slot_minutes} onChange={(e) => update(i, "slot_minutes", e.target.value)} /></Field>
            <Button variant="ghost" icon={Trash2} aria-label="Remove this block" className="text-red-600 hover:bg-red-50" onClick={() => setRows((x) => x.filter((_, j) => j !== i))} />
          </div>
        ))}
        <div className="flex flex-wrap items-center justify-between gap-2">
          <Button variant="secondary" icon={Plus} onClick={add}>Add a block</Button>
          <p className="text-xs text-ink-500">{perWeek} bookable appointment{perWeek === 1 ? "" : "s"} per week</p>
        </div>
        <ErrorState error={err} />
      </div>
    </Card>
  );
}

function TimeOff({ items, onChanged }) {
  const { showToast } = useToast();
  const [form, setForm] = useState({ start_date: todayISO(), end_date: todayISO(), reason: "" });
  const [busy, setBusy] = useState(false);
  const add = async (e) => {
    e.preventDefault();
    setBusy(true);
    try {
      const r = await api.post("/doctors/me/time-off", { ...form, reason: form.reason || null });
      showToast(r.has_existing_appointments ? "Time off added. Note: you still have appointments on these dates; cancel or reschedule them if needed." : "Time off added.", r.has_existing_appointments ? "info" : "success");
      onChanged();
    } catch (err) {
      showToast(err.message, "error");
    } finally {
      setBusy(false);
    }
  };
  const remove = async (id) => {
    try {
      await api.del(`/doctors/me/time-off/${id}`);
      onChanged();
    } catch (err) {
      showToast(err.message, "error");
    }
  };
  return (
    <Card title="Days off" subtitle="No new bookings are offered on these dates.">
      <form onSubmit={add} className="grid gap-3 sm:grid-cols-[1fr_1fr_1.4fr_auto] sm:items-end">
        <Field label="From"><input type="date" className={inputCls} min={todayISO()} value={form.start_date} onChange={(e) => setForm({ ...form, start_date: e.target.value })} /></Field>
        <Field label="Until"><input type="date" className={inputCls} min={form.start_date} value={form.end_date} onChange={(e) => setForm({ ...form, end_date: e.target.value })} /></Field>
        <Field label="Note (optional)"><input className={inputCls} maxLength={200} value={form.reason} onChange={(e) => setForm({ ...form, reason: e.target.value })} /></Field>
        <Button type="submit" icon={CalendarOff} loading={busy}>Add</Button>
      </form>
      <ul className="mt-4 divide-y divide-ink-100">
        {items.length === 0 && <li className="py-3 text-sm text-ink-500">No days off planned.</li>}
        {items.map((t) => (
          <li key={t.id} className="flex items-center justify-between gap-2 py-2.5 text-sm">
            <span><strong>{formatDate(t.start_date)}</strong>{t.end_date !== t.start_date && <> – <strong>{formatDate(t.end_date)}</strong></>}{t.reason && <span className="text-ink-500"> · {t.reason}</span>}</span>
            <Button size="sm" variant="ghost" icon={Trash2} className="text-red-600 hover:bg-red-50" onClick={() => remove(t.id)}>Remove</Button>
          </li>
        ))}
      </ul>
    </Card>
  );
}

export default function DoctorAvailability() {
  const { data, loading, error, reload } = useApi(() => api.get("/doctors/me/availability"), []);
  return (
    <div className="space-y-5">
      <PageHeader title="Availability" subtitle={`Set when patients can book online consultations (up to ${data?.booking_window_days ?? 30} days ahead).`} />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && <HoursEditor key={JSON.stringify(data.weekly_hours)} initial={data.weekly_hours} onSaved={reload} />}
      {data && <TimeOff items={data.time_off} onChanged={reload} />}
    </div>
  );
}
