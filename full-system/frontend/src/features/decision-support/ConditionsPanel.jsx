import { useState } from "react";
import { BrainCircuit, Gauge, MapPin, Search, Sparkles } from "lucide-react";
import { api } from "../../lib/api";
import { Button, Card, StatusBadge } from "../../components/ui";
import { modelLabel } from "../../hooks/useAIModel";

/** "Mumbai" / "Pune, Kochi": the cities of the seasonal-disease facts this suggestion cites. */
const seasonalIn = (c, facts) =>
  [...new Set(c.cites.filter((id) => id.startsWith("L") && facts[id]).map((id) => facts[id].city || "this area"))].join(", ");

const KIND_LABEL = { symptom: "Symptom", vitals: "Vitals", patient: "Patient", history: "History", model: "Risk result",
  lab: "Lab", report: "Report", local: "Common locally" };

/**
 * Step 3: "Check possible conditions". Measured results from the tested models and formulas, then AI suggestions
 * to consider (no percentages), each with the facts it relied on. The doctor decides.
 */
export default function ConditionsPanel({ patientId, inputs, scores }) {
  const [state, setState] = useState({ busy: false, result: null, error: null });

  const run = async () => {
    setState({ busy: true, result: null, error: null });
    try {
      setState({ busy: false, result: await api.post(`/decision-support/patients/${patientId}/conditions`, inputs), error: null });
    } catch (e) {
      setState({ busy: false, result: null, error: e.message });
    }
  };

  const measured = (state.result?.analysis.scores || scores || []).filter((s) => s.status === "ok");
  const r = state.result;
  const facts = Object.fromEntries((r?.facts || []).map((f) => [f.id, f]));

  return (
    <Card title="Possible conditions" subtitle="Measured results first, then suggestions to consider. Nothing here is a diagnosis."
      actions={<Button icon={Search} loading={state.busy} onClick={run}>Check possible conditions</Button>}>
      {!r && !state.error && (
        <p className="text-sm text-ink-500">Uses the symptoms, vitals, health history, reports, the measured results above and diseases common in your city right now.</p>
      )}
      {state.error && <p role="alert" className="text-sm font-semibold text-red-700">{state.error}</p>}
      {r && (
        <div className="space-y-4">
          <section>
            <p className="mb-2 flex items-center gap-1.5 text-sm font-semibold text-ink-700"><Gauge size={16} /> Measured risk results</p>
            {measured.length === 0 ? <p className="text-sm text-ink-500">No score could be calculated yet; see "Values still needed" further down.</p> : (
              <ul className="grid gap-2 sm:grid-cols-2">
                {measured.map((s) => (
                  <li key={s.id} className="rounded-xl border border-ink-100 p-3 text-sm">
                    <p className="font-semibold text-ink-900">{s.title}</p>
                    <p className="text-ink-700">{s.result.value !== null ? `${s.result.value} ${s.result.unit}`.trim() + " · " : ""}{s.result.category}</p>
                  </li>
                ))}
              </ul>
            )}
          </section>
          <section>
            <p className="mb-2 flex items-center gap-1.5 text-sm font-semibold text-ink-700"><Sparkles size={16} /> Other conditions to consider (AI suggestion)</p>
            {r.status !== "ok" && <p className="rounded-xl bg-amber-50 p-3 text-sm text-amber-800">{r.message}</p>}
            {r.status === "ok" && r.conditions.length === 0 && <p className="text-sm text-ink-500">The AI found nothing specific to suggest from these facts.</p>}
            <ol className="space-y-2">
              {r.conditions.map((c) => (
                <li key={c.name} className="rounded-xl border border-ink-100 p-3">
                  <div className="flex flex-wrap items-center gap-2">
                    <p className="font-display font-bold text-ink-900">{c.name}</p>
                    <StatusBadge variant={c.rank === "higher" ? "warning" : "neutral"} icon={false}>{c.rank === "higher" ? "Fits better" : "Possible"}</StatusBadge>
                    {seasonalIn(c, facts) && <StatusBadge variant="pending" icon={false}><MapPin size={12} className="mr-0.5 inline" />Seasonal in {seasonalIn(c, facts)}</StatusBadge>}
                  </div>
                  <p className="mt-1 text-sm text-ink-700">{c.why.replace(/\[([A-Z]\d+)\]/g, "")}</p>
                  <ul className="mt-2 space-y-0.5 text-xs text-ink-500">
                    {c.cites.filter((id) => facts[id]).map((id) => (
                      <li key={id}><span className="font-semibold text-ink-600">{KIND_LABEL[facts[id].kind] || id}:</span> {facts[id].text}</li>
                    ))}
                  </ul>
                </li>
              ))}
            </ol>
            <p className="mt-3 flex items-start gap-1.5 text-xs text-ink-400">
              <BrainCircuit size={14} className="mt-0.5 shrink-0" />
              {r.disclaimer}{r.model ? ` Written by ${modelLabel(r.model)}; every reason was checked against the facts above.` : ""}
            </p>
          </section>
        </div>
      )}
    </Card>
  );
}
