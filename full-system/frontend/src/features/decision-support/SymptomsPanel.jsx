import { useState } from "react";
import { Plus } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, Card, ErrorState, Loading, inputCls } from "../../components/ui";
import { BookingAnswers, IntakeRecordView, SymptomList, UrgentBanner, VitalsRow } from "../booking/IntakeParts";

/** What the patient, reception and the doctor wrote (last 30 days), the latest vitals, and "Additional symptoms". */
export default function SymptomsPanel({ patientId, onChanged }) {
  const { showToast } = useToast();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${patientId}/intake`), [patientId]);
  const [text, setText] = useState("");
  const [duration, setDuration] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");

  const add = async (e) => {
    e.preventDefault();
    if (text.trim().length < 2) return setErr("Write the symptoms first.");
    setBusy(true);
    setErr("");
    try {
      await api.post(`/patients/${patientId}/symptoms`, { text: text.trim(), duration: duration.trim() || null });
      setText("");
      setDuration("");
      showToast("Added to the symptoms.", "success");
      reload();
      onChanged?.();
    } catch (e2) {
      setErr(e2.message);
    } finally {
      setBusy(false);
    }
    return undefined;
  };

  return (
    <Card title="Symptoms" subtitle="From the patient when booking, reception at check-in and you. Last 30 days; each entry shows who wrote it.">
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && (
        <div className="space-y-3">
          {/* Wide screens use both halves so the doctor scrolls less: warning signs beside the vitals, the entries in
              two columns, and the booking answers beside the check-in record. One item alone takes the full width. */}
          <div className="flex flex-col gap-3 lg:flex-row lg:items-start [&>*]:min-w-0 lg:[&>*]:flex-1">
            <UrgentBanner urgent={data.urgent} />
            {data.latest_vitals && <VitalsRow vitals={data.latest_vitals} />}
          </div>
          <SymptomList entries={data.entries} className="grid gap-2 lg:grid-cols-2"
            empty="No symptoms recorded yet. Add what the patient tells you below." />
          <div className="flex flex-col gap-3 lg:flex-row lg:items-start [&>*]:min-w-0 lg:[&>*]:flex-1">
            <BookingAnswers answers={data.answers} />
            <IntakeRecordView record={data.intake_record} />
          </div>
          <form onSubmit={add} className="grid gap-2 border-t border-ink-100 pt-3 sm:grid-cols-[1fr_160px_auto] sm:items-start">
            <label htmlFor="extra-symptoms" className="sr-only">Additional symptoms</label>
            <textarea id="extra-symptoms" value={text} onChange={(e) => setText(e.target.value)} rows={2} maxLength={1000}
              placeholder="Additional symptoms (anything the patient missed)" className={`${inputCls} resize-none`} />
            <input value={duration} onChange={(e) => setDuration(e.target.value)} maxLength={100} placeholder="For how long?" className={inputCls} aria-label="For how long" />
            <Button type="submit" icon={Plus} loading={busy}>Add</Button>
          </form>
          {err && <p role="alert" className="text-sm font-semibold text-red-700">{err}</p>}
        </div>
      )}
    </Card>
  );
}
