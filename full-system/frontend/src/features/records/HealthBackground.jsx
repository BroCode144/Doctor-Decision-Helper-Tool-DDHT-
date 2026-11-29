import { useState } from "react";
import { AlertTriangle, CheckCircle2, HelpCircle, Plus, Scissors, ShieldAlert, Stethoscope, Trash2, Users } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDate } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { Button, Card, ErrorState, Field, Loading, Select, inputCls } from "../../components/ui";

const KINDS = {
  ALLERGY: { title: "Allergies", one: "Allergy", name: "Medicine, food or other", detail: "Reaction (e.g. rash, swelling)", icon: ShieldAlert, key: "allergies" },
  SURGERY: { title: "Past surgeries", one: "Past surgery", name: "Operation", detail: "Year", icon: Scissors, key: "surgeries" },
  CONDITION: { title: "Long-term conditions", one: "Long-term condition", name: "Condition", detail: "Since when / notes", icon: Stethoscope, key: "conditions" },
  FAMILY: { title: "Family history", one: "Family history", name: "Condition", detail: "Which relative, at what age", icon: Users, key: "family" },
};

/** Allergies, surgeries, conditions and family history. `compact` = the always-visible strip on the doctor's view. */
export function AllergyStrip({ patientId }) {
  const { data } = useApi(() => api.get(`/patients/${patientId}/history`), [patientId]);
  if (!data) return null;
  return (
    <div className="mt-3 flex flex-wrap gap-2 text-sm">
      {data.allergy_status === "RECORDED" && (
        <span className="inline-flex items-center gap-1.5 rounded-lg bg-red-50 px-2.5 py-1 font-semibold text-red-800 ring-1 ring-red-200">
          <AlertTriangle size={15} /> Allergic to: {data.allergies.map((a) => a.name).join(", ")}
        </span>
      )}
      {data.allergy_status === "NONE_KNOWN" && (
        <span className="inline-flex items-center gap-1.5 rounded-lg bg-green-50 px-2.5 py-1 text-green-800 ring-1 ring-green-200"><CheckCircle2 size={15} /> No known allergies</span>
      )}
      {data.allergy_status === "NOT_RECORDED" && (
        <span className="inline-flex items-center gap-1.5 rounded-lg bg-amber-50 px-2.5 py-1 font-semibold text-amber-800 ring-1 ring-amber-200"><HelpCircle size={15} /> Allergies not recorded: ask the patient</span>
      )}
      {data.surgeries.length > 0 && (
        <span className="inline-flex items-center gap-1.5 rounded-lg bg-ink-50 px-2.5 py-1 text-ink-700 ring-1 ring-ink-100">
          <Scissors size={15} /> Surgeries: {data.surgeries.map((s) => `${s.name}${s.detail ? ` (${s.detail})` : ""}`).join(", ")}
        </span>
      )}
    </div>
  );
}

export default function HealthBackground({ patientId, canEdit = true, viewerRole }) {
  const { showToast } = useToast();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${patientId}/history`), [patientId]);
  const [form, setForm] = useState({ kind: "", name: "", detail: "" });
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");

  const call = async (fn, msg) => {
    setBusy(true);
    setErr("");
    try {
      await fn();
      if (msg) showToast(msg, "success");
      setForm({ kind: "", name: "", detail: "" });
      reload();
    } catch (e) {
      setErr(e.message);
    } finally {
      setBusy(false);
    }
  };
  const add = (e) => {
    e.preventDefault();
    if (!form.kind) return setErr("Choose what you are adding.");
    if (form.name.trim().length < 2) return setErr("Enter a name.");
    return call(() => api.post(`/patients/${patientId}/history`, { kind: form.kind, name: form.name.trim(), detail: form.detail.trim() || null }), "Added.");
  };

  if (loading) return <Card><Loading /></Card>;
  if (error) return <ErrorState error={error} onRetry={reload} />;

  return (
    <Card title="Allergies and health history" subtitle="Shown to doctors you allow, before they decide anything. Each entry says who added it.">
      {data.allergy_status === "NOT_RECORDED" && (
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-amber-50 p-3 text-sm text-amber-800">
          <span className="flex items-center gap-2 font-semibold"><HelpCircle size={17} /> Allergies are not recorded yet.</span>
          {canEdit && <Button size="sm" variant="secondary" loading={busy} onClick={() => call(() => api.post(`/patients/${patientId}/history`, { kind: "NO_KNOWN_ALLERGIES" }), "Saved: no known allergies.")}>No known allergies</Button>}
        </div>
      )}
      {data.allergy_status === "NONE_KNOWN" && (
        <p className="mb-4 flex items-center gap-2 rounded-xl bg-green-50 p-3 text-sm text-green-800">
          <CheckCircle2 size={17} /> No known allergies (recorded by {data.no_known_allergies.added_by_name}, {formatDate(data.no_known_allergies.created_at)})
        </p>
      )}
      <div className="grid gap-4 md:grid-cols-2">
        {Object.entries(KINDS).map(([kind, k]) => {
          const Icon = k.icon;
          const items = data[k.key];
          return (
            <div key={kind}>
              <p className={`mb-2 flex items-center gap-1.5 text-sm font-semibold ${kind === "ALLERGY" ? "text-red-700" : "text-ink-700"}`}><Icon size={16} /> {k.title}</p>
              {items.length === 0 ? <p className="text-sm text-ink-400">None recorded</p> : (
                <ul className="space-y-1.5">
                  {items.map((it) => (
                    <li key={it.id} className={`flex items-start justify-between gap-2 rounded-lg px-3 py-2 text-sm ${kind === "ALLERGY" ? "bg-red-50 text-red-900" : "bg-ink-50 text-ink-800"}`}>
                      <span>
                        <span className="font-semibold">{it.name}</span>{it.detail && <span> · {it.detail}</span>}
                        <span className="block text-xs text-ink-500">{it.added_by_role === "PATIENT" ? "Patient-reported" : "Added by a doctor"} · {formatDate(it.created_at)}</span>
                      </span>
                      {canEdit && (viewerRole !== "PATIENT" || it.added_by_role === "PATIENT") && (
                        <button type="button" aria-label={`Remove ${it.name}`} className="text-ink-400 hover:text-red-600" onClick={() => call(() => api.del(`/patients/${patientId}/history/${it.id}`), "Removed.")}>
                          <Trash2 size={15} />
                        </button>
                      )}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          );
        })}
      </div>
      {canEdit && (
        <form onSubmit={add} className="mt-5 grid gap-3 border-t border-ink-100 pt-4 sm:grid-cols-[180px_1fr_1fr_auto] sm:items-end">
          <Field label="Add"><Select value={form.kind} onChange={(v) => setForm((s) => ({ ...s, kind: v }))} placeholder="Choose"
            options={Object.entries(KINDS).map(([value, k]) => ({ value, label: k.one }))} /></Field>
          <Field label={form.kind ? KINDS[form.kind].name : "Name"}><input value={form.name} onChange={(e) => setForm((s) => ({ ...s, name: e.target.value }))} maxLength={200} className={inputCls} /></Field>
          <Field label={form.kind ? KINDS[form.kind].detail : "Details"}><input value={form.detail} onChange={(e) => setForm((s) => ({ ...s, detail: e.target.value }))} maxLength={300} className={inputCls} /></Field>
          <Button type="submit" icon={Plus} loading={busy}>Add</Button>
        </form>
      )}
      {err && <p role="alert" className="mt-2 text-sm font-semibold text-red-700">{err}</p>}
    </Card>
  );
}
