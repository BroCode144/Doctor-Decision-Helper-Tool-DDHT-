import { useState } from "react";
import { ChevronDown, ChevronUp, ClipboardList, Plus } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, ErrorState, Loading, inputCls } from "../../components/ui";
import { BookingAnswers, IntakeRecordView, SymptomList, UrgentBanner, VitalsRow } from "../booking/IntakeParts";

/** This visit's symptoms and vitals. Visible to the appointment's doctor and the patient; the doctor can add more. */
export default function VisitIntake({ apptId, isDoctor, startOpen = false }) {
  const [open, setOpen] = useState(startOpen);
  return (
    <div className="mt-3 rounded-xl border border-ink-100">
      <button type="button" onClick={() => setOpen((o) => !o)} aria-expanded={open}
        className="flex w-full items-center justify-between gap-2 px-3 py-2 text-left text-sm font-semibold text-ink-700 hover:bg-ink-50">
        <span className="flex items-center gap-2"><ClipboardList size={16} className="text-ink-400" /> Symptoms and check-in</span>
        {open ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
      </button>
      {open && <Body apptId={apptId} isDoctor={isDoctor} />}
    </div>
  );
}

function Body({ apptId, isDoctor }) {
  const { showToast } = useToast();
  const { data, loading, error, reload } = useApi(() => api.get(`/appointments/${apptId}/intake`), [apptId]);
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");

  const add = async (e) => {
    e.preventDefault();
    if (text.trim().length < 2) return setErr("Write the symptoms first.");
    setBusy(true);
    setErr("");
    try {
      await api.post(`/appointments/${apptId}/symptoms`, { text: text.trim() });
      setText("");
      showToast("Added.", "success");
      reload();
    } catch (e2) {
      setErr(e2.message);
    } finally {
      setBusy(false);
    }
    return undefined;
  };

  if (loading) return <div className="p-3"><Loading /></div>;
  if (error) return <div className="p-3"><ErrorState error={error} onRetry={reload} /></div>;
  return (
    <div className="space-y-2 border-t border-ink-100 p-3">
      <UrgentBanner urgent={data.urgent} />
      <SymptomList entries={data.entries} empty="Nothing recorded yet. Reception adds the symptoms at check-in." />
      <BookingAnswers answers={data.answers} />
      <IntakeRecordView record={data.intake_record} />
      {data.vitals.map((v) => <VitalsRow key={v.id} vitals={v} />)}
      {isDoctor && (
        <form onSubmit={add} className="flex flex-col gap-2 sm:flex-row sm:items-start">
          <label htmlFor={`add-${apptId}`} className="sr-only">Additional symptoms</label>
          <textarea id={`add-${apptId}`} value={text} onChange={(e) => setText(e.target.value)} rows={2} maxLength={1000}
            placeholder="Additional symptoms the patient mentioned" className={`${inputCls} resize-none`} />
          <Button type="submit" size="sm" icon={Plus} loading={busy}>Add</Button>
        </form>
      )}
      {err && <p role="alert" className="text-sm font-semibold text-red-700">{err}</p>}
    </div>
  );
}
