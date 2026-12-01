import { Link, NavLink, Outlet, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { api } from "../../lib/api";
import { formatDate, initials } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AccessDenied, ErrorState, Loading, StatusBadge } from "../../components/ui";
import RequestAccess from "../../features/records/RequestAccess";
import { AllergyStrip } from "../../features/records/HealthBackground";
import { useDecisionSupportEnabled } from "../../features/decision-support";

const TABS = [
  ["", "Overview"], ["history", "History"], ["timeline", "Timeline"], ["records", "Records"], ["documents", "Documents"],
  ["diagnoses", "Diagnoses"], ["prescriptions", "Prescriptions"], ["consultations", "Consultations"],
  ["upload", "Upload"], ["ai", "AI Assistant"], ["compare", "Compare Reports"],
];
const DECISION_TAB = ["decision", "Decision support"];

/**
 * Asks the SERVER for the access decision (logged as ACCESS_GRANTED/DENIED).
 * When denied, no tab (and therefore no medical request) is rendered. Every tab's
 * own API call is authorized again by the backend.
 */
export default function PatientWorkspace() {
  const { patientId } = useParams();
  const decisionSupport = useDecisionSupportEnabled();
  const { data, loading, error, reload } = useApi(async () => {
    const check = await api.get(`/patients/${patientId}/access`);
    if (!check.access.granted) return { check, profile: null };
    return { check, profile: await api.get(`/patients/${patientId}`) };
  }, [patientId]);

  const back = <Link to="/doctor/patients" className="mb-4 inline-flex items-center gap-1 text-sm font-semibold text-ink-500 hover:text-ink-800"><ArrowLeft size={16} /> Back to patients</Link>;

  if (loading) return <Loading label="Checking authorization…" />;
  if (error?.isAccessDenied) return <div>{back}<AccessDenied reason={error.reason} access={error.access} /></div>;
  if (error) return <div>{back}<ErrorState error={error} onRetry={reload} /></div>;
  if (!data.check.access.granted) {
    const { access, consent_request: request } = data.check;
    return (
      <div>
        {back}
        <AccessDenied reason={access.reason} access={access} patientName={`${data.check.patient.name} (${data.check.patient.id})`}>
          {access.doctor_verified && !access.consent && <RequestAccess patientId={patientId} state={request} onSent={reload} />}
        </AccessDenied>
      </div>
    );
  }

  const p = data.profile;
  return (
    <div>
      {back}
      <div className="mb-4 rounded-2xl border border-ink-100 bg-white p-5 shadow-sm">
        <div className="flex flex-wrap items-center gap-4">
          <div className="flex h-12 w-12 items-center justify-center rounded-full bg-brand-100 font-bold text-brand-700">{initials(p.name)}</div>
          <div className="min-w-[240px] flex-1">
            <p className="font-display text-xl font-bold text-ink-900">{p.name}</p>
            <p className="text-sm text-ink-500">{p.id} · {p.gender} · DOB {formatDate(p.date_of_birth)} · Blood group {p.blood_group || "—"}</p>
          </div>
          <div className="flex flex-wrap gap-2">
            <StatusBadge variant="success">ACCESS GRANTED</StatusBadge>
            <StatusBadge variant="success">Consent: YES</StatusBadge>
            <StatusBadge variant="neutral" icon={false}>Previous visit: {data.check.access.previous_visit ? "YES" : "NO"}</StatusBadge>
          </div>
        </div>
        <AllergyStrip patientId={patientId} />
        <nav className="mt-4 flex gap-1 overflow-x-auto border-t border-ink-100 pt-3" aria-label="Patient sections">
          {(decisionSupport ? [TABS[0], DECISION_TAB, ...TABS.slice(1)] : TABS).map(([to, label]) => (
            <NavLink key={label} to={to} end={to === ""}
              className={({ isActive }) => `rounded-lg px-3 py-1.5 text-sm font-semibold whitespace-nowrap ${isActive ? "bg-brand-50 text-brand-700" : "text-ink-500 hover:bg-ink-50 hover:text-ink-800"}`}>
              {label}
            </NavLink>
          ))}
        </nav>
      </div>
      <Outlet context={{ patientId, profile: p }} />
    </div>
  );
}
