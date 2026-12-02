import { useState } from "react";
import { MapPin, Plus, Trash2 } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, Card, EmptyState, ErrorState, Field, Loading, PageHeader, Select, StatusBadge, Table, inputCls } from "../../components/ui";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const MONTH_OPTIONS = MONTHS.map((m, i) => ({ value: String(i + 1), label: m }));
const BLANK = { city: "", disease: "", start_month: "", end_month: "", level: "HIGH", source: "", note: "" };

/** Diseases that are common in a city in certain months. Used only as context for the doctor's "conditions to consider". */
export default function AdminLocalDiseases() {
  const { showToast } = useToast();
  const { data, loading, error, reload } = useApi(() => api.get("/admin/local-diseases"), []);
  const [f, setF] = useState(BLANK);
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const set = (k) => (v) => setF((s) => ({ ...s, [k]: v }));

  const add = async (e) => {
    e.preventDefault();
    setErr("");
    if (!f.city.trim() || !f.disease.trim() || !f.start_month || !f.end_month || !f.source.trim()) {
      setErr("City, disease, both months and the source are required.");
      return;
    }
    setBusy(true);
    try {
      await api.post("/admin/local-diseases", { ...f, start_month: Number(f.start_month), end_month: Number(f.end_month), note: f.note || null });
      showToast("Added.", "success");
      setF(BLANK);
      reload();
    } catch (e2) {
      setErr(e2.message);
    } finally {
      setBusy(false);
    }
  };

  const remove = async (row) => {
    try {
      await api.del(`/admin/local-diseases/${row.id}`);
      reload();
    } catch (e) {
      showToast(e.message, "error");
    }
  };

  return (
    <div className="space-y-5">
      <PageHeader title="Local diseases"
        subtitle="Which diseases are common in a city at certain times of year (e.g. dengue after the monsoon). Doctors in that city see them as context when checking possible conditions. Always give the source, e.g. IDSP weekly outbreak reports." />
      <Card title="Add a pattern">
        <form onSubmit={add} className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <Field label="City" required><input value={f.city} onChange={(e) => set("city")(e.target.value)} maxLength={100} placeholder="e.g. Hyderabad" className={inputCls} /></Field>
          <Field label="Disease" required><input value={f.disease} onChange={(e) => set("disease")(e.target.value)} maxLength={120} placeholder="e.g. Dengue" className={inputCls} /></Field>
          <Field label="From month" required><Select value={f.start_month} onChange={set("start_month")} options={MONTH_OPTIONS} placeholder="Choose" /></Field>
          <Field label="To month" required hint="Can wrap over the new year (Nov to Feb)"><Select value={f.end_month} onChange={set("end_month")} options={MONTH_OPTIONS} placeholder="Choose" /></Field>
          <Field label="How common"><Select value={f.level} onChange={set("level")} options={[{ value: "HIGH", label: "Very common" }, { value: "MEDIUM", label: "Common" }]} /></Field>
          <Field label="Source" required><input value={f.source} onChange={(e) => set("source")(e.target.value)} maxLength={200} placeholder="e.g. IDSP weekly reports 2023-2025" className={inputCls} /></Field>
          <Field label="Note"><input value={f.note} onChange={(e) => set("note")(e.target.value)} maxLength={300} className={inputCls} /></Field>
          <div className="flex items-end"><Button type="submit" icon={Plus} loading={busy} className="w-full">Add</Button></div>
          {err && <p role="alert" className="text-sm font-semibold text-red-700 sm:col-span-2 lg:col-span-4">{err}</p>}
        </form>
      </Card>
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && data.length === 0 && <Card><EmptyState title="No patterns yet" icon={MapPin} /></Card>}
      {data?.length > 0 && (
        <Card padded={false}>
          <Table rows={data} columns={[
            { key: "city", header: "City" },
            { key: "disease", header: "Disease" },
            { key: "months", header: "Months", render: (r) => `${MONTHS[r.start_month - 1]} – ${MONTHS[r.end_month - 1]}` },
            { key: "level", header: "How common", render: (r) => <StatusBadge variant={r.level === "HIGH" ? "warning" : "neutral"} icon={false}>{r.level === "HIGH" ? "Very common" : "Common"}</StatusBadge> },
            { key: "source", header: "Source" },
            { key: "actions", header: "", render: (r) => <Button size="sm" variant="ghost" icon={Trash2} className="text-red-600" onClick={() => remove(r)}>Remove</Button> },
          ]} />
        </Card>
      )}
    </div>
  );
}
