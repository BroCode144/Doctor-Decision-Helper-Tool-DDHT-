import { useState } from "react";
import { Save } from "lucide-react";
import { useAuth, useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { useApi } from "../../hooks/useApi";
import { Button, Card, ErrorState, Field, Loading, PageHeader, inputCls } from "../../components/ui";


const EDITABLE = [
  ["phone", "Phone"], ["address", "Address"], ["emergency_contact", "Emergency contact"],
  ["blood_group", "Blood group"], ["gender", "Gender"],
];

function ProfileForm({ profile, onSaved }) {
  const { showToast } = useToast();
  const [form, setForm] = useState(() => Object.fromEntries([...EDITABLE.map(([k]) => [k, profile[k] || ""]), ["date_of_birth", profile.date_of_birth || ""]]));
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(null);
  const save = async (e) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const body = Object.fromEntries(Object.entries(form).map(([k, v]) => [k, v === "" ? null : v]));
      await api.patch(`/patients/${profile.id}/profile`, body);
      showToast("Profile updated.", "success");
      onSaved();
    } catch (err) {
      setError(err);
    } finally {
      setBusy(false);
    }
  };
  return (
    <form onSubmit={save} className="grid gap-4 sm:grid-cols-2">
      <Field label="Full name"><input className={inputCls} value={profile.name} disabled /></Field>
      <Field label="Email"><input className={inputCls} value={profile.email} disabled /></Field>
      <Field label="Date of birth"><input type="date" className={inputCls} value={form.date_of_birth} onChange={(e) => setForm({ ...form, date_of_birth: e.target.value })} /></Field>
      {EDITABLE.map(([k, label]) => (
        <Field key={k} label={label}><input className={inputCls} value={form[k]} onChange={(e) => setForm({ ...form, [k]: e.target.value })} /></Field>
      ))}
      <div className="sm:col-span-2"><ErrorState error={error} /></div>
      <div className="flex justify-end sm:col-span-2"><Button type="submit" icon={Save} loading={busy}>Save changes</Button></div>
    </form>
  );
}



export default function PatientProfile() {
  const { user } = useAuth();
  const { data, loading, error, reload } = useApi(() => api.get(`/patients/${user.patient_id}`), [user.patient_id]);
  return (
    <div>
      <PageHeader title="My profile" subtitle={`Patient ID ${user.patient_id}`} />
      {loading && <Loading />}
      <ErrorState error={error} onRetry={reload} />
      {data && <Card><ProfileForm key={data.id + data.phone} profile={data} onSaved={reload} /></Card>}
    </div>
  );
}
