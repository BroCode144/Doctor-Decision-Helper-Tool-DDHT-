import { useMemo, useState } from "react";
import { Ban, CalendarClock, Eye, FileText, History, ShieldCheck, Sparkles, Upload } from "lucide-react";
import { api } from "../lib/api";
import { formatDateTime } from "../lib/format";
import { useApi } from "../hooks/useApi";
import { AutoBadge, Card, EmptyState, ErrorState, Loading, PageHeader, SearchInput, Select, Table } from "../components/ui";

const TITLES = {
  admin: ["Access history", "System-wide audit log: logins, access decisions, consent changes, uploads, AI use and admin operations."],
  doctor: ["My access history", "Every access decision, upload and AI request you made."],
  patient: ["Who viewed my records", "Every time someone opened, uploaded or asked the AI about your records, and every attempt that was blocked."],
};

// Plain-language descriptions for the patient's own log.
const FRIENDLY = {
  ACCESS_GRANTED: [Eye, "Opened your records"],
  ACCESS_DENIED: [Ban, "Tried to open your records and was blocked"],
  RECORD_VIEWED: [Eye, "Viewed a record"],
  RECORD_CREATED: [FileText, "Added a record"],
  RECORD_STATUS_CHANGED: [FileText, "Changed a record's status"],
  DOCUMENT_VIEWED: [Eye, "Opened a document"],
  DOCUMENT_UPLOADED: [Upload, "Uploaded a document"],
  DOCUMENT_UPLOAD_REJECTED: [Ban, "Upload was rejected"],
  DOCUMENT_DELETED: [FileText, "Deleted an upload"],
  AI_QUERY: [Sparkles, "Asked the AI about your records"],
  AI_SUMMARY: [Sparkles, "Made an AI summary of your history"],
  REPORT_COMPARISON: [Sparkles, "Compared your reports with AI"],
  CONSENT_GRANTED: [ShieldCheck, "Permission given to a doctor"],
  CONSENT_REVOKED: [ShieldCheck, "Permission taken back"],
  APPOINTMENT_REQUESTED: [CalendarClock, "Requested an appointment"],
  APPOINTMENT_CONFIRMED: [CalendarClock, "Confirmed an appointment"],
  APPOINTMENT_RESCHEDULED: [CalendarClock, "Moved an appointment"],
  APPOINTMENT_CANCELLED: [CalendarClock, "Cancelled an appointment"],
  CONSULTATION_COMPLETED: [CalendarClock, "Appointment marked completed"],
  CONSULTATION_NO_SHOW: [CalendarClock, "Appointment marked as missed"],
  VISIT_RECORDED: [FileText, "Visit added to your file"],
};

function PatientLog({ rows }) {
  if (!rows.length) return <EmptyState title="Nothing yet" message="When anyone opens your records it will be listed here." icon={History} />;
  return (
    <ul className="divide-y divide-ink-100">
      {rows.map((l) => {
        const [Icon, text] = FRIENDLY[l.action] || [History, l.action.replaceAll("_", " ").toLowerCase()];
        const blocked = l.result !== "SUCCESS";
        const who = l.user_name || l.user_email || "System";
        return (
          <li key={l.id} className="flex items-start gap-3 px-5 py-3.5">
            <span className={`mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg ${blocked ? "bg-red-50 text-red-600" : "bg-ink-100 text-ink-600"}`}><Icon size={17} /></span>
            <div className="min-w-0 flex-1">
              <p className="text-sm text-ink-800">
                <span className="font-semibold">{who}</span>
                {l.user_role && <span className="text-ink-400"> ({l.user_role.toLowerCase()})</span>} · {text}
              </p>
              <p className="mt-0.5 text-xs text-ink-500">{formatDateTime(l.timestamp)}{l.reason && blocked ? ` · ${l.reason}` : ""}</p>
            </div>
            {blocked && <AutoBadge value={l.result} />}
          </li>
        );
      })}
    </ul>
  );
}
const ACTIONS = ["LOGIN_SUCCESS", "LOGIN_FAILURE", "ACCESS_GRANTED", "ACCESS_DENIED", "CONSENT_GRANTED", "CONSENT_REVOKED", "RECORD_VIEWED",
  "DOCUMENT_UPLOADED", "DOCUMENT_UPLOAD_REJECTED", "DOCUMENT_VIEWED", "DOCUMENT_DELETED", "AI_QUERY", "AI_SUMMARY", "REPORT_COMPARISON", "DOCTOR_VERIFIED",
  "APPOINTMENT_REQUESTED", "APPOINTMENT_CONFIRMED", "APPOINTMENT_RESCHEDULED", "APPOINTMENT_CANCELLED", "AVAILABILITY_UPDATED",
  "CONSULTATION_COMPLETED", "CONSULTATION_NO_SHOW", "VISIT_RECORDED", "ADMIN_OPERATION"];

export default function AccessLogPage({ scope }) {
  const [action, setAction] = useState("");
  const [result, setResult] = useState("");
  const [q, setQ] = useState("");
  const { data, loading, error, reload } = useApi(() => api.get("/access-logs", { action, result, limit: 500 }), [action, result]);
  const rows = useMemo(() => (data || []).filter((l) => !q || JSON.stringify(l).toLowerCase().includes(q.toLowerCase())), [data, q]);
  const [title, subtitle] = TITLES[scope];
  // Search and the filters on one full-width line above the list (search gets the most room).
  const filters = (
    <>
      <SearchInput value={q} onChange={setQ} placeholder={scope === "patient" ? "Search by name" : "Search user, patient, reason…"} />
      {scope !== "patient" && <div><Select value={action} onChange={setAction} placeholder="All actions" options={ACTIONS.map((a) => ({ value: a, label: a }))} /></div>}
      <div><Select value={result} onChange={setResult} placeholder="All results" options={["SUCCESS", "DENIED", "FAILURE"].map((a) => ({ value: a, label: scope === "patient" ? { SUCCESS: "Allowed", DENIED: "Blocked", FAILURE: "Failed" }[a] : a }))} /></div>
    </>
  );
  return (
    <div>
      <PageHeader title={title} subtitle={subtitle} />
      <Card padded={false}>
        <div className={`grid gap-3 border-b border-ink-100 p-4 ${scope === "patient" ? "sm:grid-cols-[minmax(0,1fr)_220px]" : "sm:grid-cols-[2fr_1fr_1fr]"} sm:[&>label]:max-w-none`}>{filters}</div>
        {loading && <Loading />}
        {error && <div className="p-4"><ErrorState error={error} onRetry={reload} /></div>}
        {data && scope === "patient" && <PatientLog rows={rows} />}
        {data && scope !== "patient" && (
          <Table rows={rows} empty={<EmptyState title="No log entries" icon={History} />} columns={[
            { key: "timestamp", header: "Time", render: (l) => <span className="text-xs whitespace-nowrap">{formatDateTime(l.timestamp)}</span> },
            { key: "user", header: "User", render: (l) => <span className="text-xs">{l.user_name || l.user_email || "—"}<br /><span className="text-ink-400">{l.user_role?.toLowerCase()}</span></span> },
            { key: "action", header: "Action", render: (l) => <span className="font-mono text-xs font-semibold">{l.action}</span> },
            { key: "patient", header: "Patient", render: (l) => (l.patient_id ? <span className="text-xs">{l.patient_name}<br /><span className="text-ink-400">{l.patient_id}</span></span> : "—") },
            { key: "resource", header: "Resource", render: (l) => <span className="text-xs">{l.resource_type || "—"}{l.resource_id ? ` · ${l.resource_id}` : ""}</span> },
            { key: "result", header: "Result", render: (l) => <AutoBadge value={l.result} /> },
            { key: "reason", header: "Reason", render: (l) => <span className="text-xs text-ink-600">{l.reason || "—"}</span> },
          ]} />
        )}
      </Card>
    </div>
  );
}
