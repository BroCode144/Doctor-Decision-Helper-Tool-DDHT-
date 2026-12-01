import { useState } from "react";
import { CalendarClock, Check, CheckCircle2, Clock, MessageSquareText, Stethoscope, UserRound, UserX, X } from "lucide-react";
import { useToast } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatDateTime } from "../../lib/format";
import { APPOINTMENT_STATUS, fmtSlot, fmtTime, relative } from "../../lib/time";
import { Button, Field, Modal, StatusBadge, inputCls } from "../../components/ui";
import SlotPicker from "./SlotPicker";
import VisitIntake from "./VisitIntake";

/** One appointment, with the actions the server says this viewer may take. */
export default function AppointmentCard({ appt, viewerRole, onChanged, highlight = false }) {
  const { showToast } = useToast();
  const [now] = useState(() => Date.now());
  const [modal, setModal] = useState(null); // "cancel" | "reschedule" | "noshow"
  const [reason, setReason] = useState("");
  const [slot, setSlot] = useState(null);
  const [busy, setBusy] = useState(false);
  const isDoctor = viewerRole === "DOCTOR";
  const status = statusFor(appt);
  const declining = isDoctor && appt.status === "REQUESTED";

  const run = async (fn, okMsg) => {
    setBusy(true);
    try {
      await fn();
      showToast(okMsg, "success");
      setModal(null);
      setReason("");
      setSlot(null);
      onChanged?.();
    } catch (e) {
      showToast(e.message, "error");
    } finally {
      setBusy(false);
    }
  };

  const hasActions = appt.can_confirm || appt.can_reschedule || appt.can_cancel || appt.can_complete || appt.can_mark_no_show;

  return (
    <article className={`rounded-2xl border bg-white p-4 shadow-sm transition-shadow sm:p-5 ${highlight ? "border-brand-400 ring-2 ring-brand-200" : "border-ink-100"}`}>
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div className="flex items-start gap-3">
          <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-700">
            {isDoctor ? <UserRound size={20} /> : <Stethoscope size={20} />}
          </span>
          <div>
            <p className="font-display text-base font-bold text-ink-900">{isDoctor ? appt.patient.name : appt.doctor.name}</p>
            <p className="text-xs text-ink-500">
              {isDoctor
                ? [appt.patient.id, appt.patient.gender].filter(Boolean).join(" · ")
                : [appt.doctor.specialization, appt.doctor.hospital].filter(Boolean).join(" · ")}
            </p>
          </div>
        </div>
        <StatusBadge variant={status.variant}>{status.label}</StatusBadge>
      </div>

      <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-ink-700">
        <span className="inline-flex items-center gap-1.5"><CalendarClock size={15} className="text-ink-400" /> {fmtSlot(appt.start_at, appt.end_at)}</span>
        <span className="inline-flex items-center gap-1.5 text-ink-500"><Clock size={15} className="text-ink-400" /> {appt.duration_minutes} min consultation</span>
        {["REQUESTED", "CONFIRMED"].includes(appt.status) && <span className="text-xs text-ink-400">{relative(appt.start_at, now)}</span>}
      </div>
      {appt.reason && (
        <p className="mt-3 flex gap-2 rounded-xl bg-ink-50 px-3 py-2 text-sm text-ink-700">
          <MessageSquareText size={16} className="mt-0.5 shrink-0 text-ink-400" /><span>{appt.reason}</span>
        </p>
      )}
      {appt.status === "CANCELLED" && appt.cancel_reason && <p className="mt-2 text-xs text-ink-500">Cancellation note: {appt.cancel_reason}</p>}
      <Hint appt={appt} isDoctor={isDoctor} />
      {["REQUESTED", "CONFIRMED", "COMPLETED"].includes(appt.status) && (viewerRole === "DOCTOR" || viewerRole === "PATIENT") && (
        <VisitIntake apptId={appt.id} isDoctor={isDoctor} startOpen={highlight && isDoctor} />
      )}

      {!isDoctor && appt.reschedule_until && !appt.can_reschedule && appt.can_cancel && (
        <p className="mt-3 rounded-xl bg-amber-50 px-3 py-2 text-xs text-amber-800">
          The time can only be changed up to 6 hours before the appointment. You can still cancel it and book a new time.
        </p>
      )}

      {hasActions && (
        <div className="mt-4 flex flex-wrap items-center justify-end gap-2 border-t border-ink-100 pt-3">
          {appt.can_cancel && (
            <Button size="sm" variant="ghost" icon={X} className="text-red-600 hover:bg-red-50" onClick={() => setModal("cancel")}>
              {declining ? "Decline" : "Cancel"}
            </Button>
          )}
          {appt.can_reschedule && <Button size="sm" variant="secondary" icon={CalendarClock} onClick={() => setModal("reschedule")}>Reschedule</Button>}
          {appt.can_mark_no_show && <Button size="sm" variant="secondary" icon={UserX} onClick={() => setModal("noshow")}>Patient didn&apos;t come</Button>}
          {appt.can_confirm && (
            <Button size="sm" icon={Check} loading={busy && !modal}
              onClick={() => run(() => api.patch(`/appointments/${appt.id}`, { status: "CONFIRMED" }), "Appointment confirmed. The patient has been notified.")}>
              Confirm
            </Button>
          )}
          {appt.can_complete && (
            <Button size="sm" icon={CheckCircle2} onClick={() => setModal("complete")}>Mark completed</Button>
          )}
        </div>
      )}

      <Modal open={modal === "cancel"} onClose={() => setModal(null)} size="sm" title={declining ? "Decline this request?" : "Cancel this appointment?"}
        footer={<>
          <Button variant="secondary" onClick={() => setModal(null)}>Keep it</Button>
          <Button variant="danger" loading={busy}
            onClick={() => run(() => api.post(`/appointments/${appt.id}/cancel`, { reason: reason || null }),
              declining ? "Request declined. The patient has been notified." : "Appointment cancelled.")}>
            {declining ? "Decline" : "Cancel appointment"}
          </Button>
        </>}>
        <p className="text-sm text-ink-700">{fmtSlot(appt.start_at, appt.end_at)} with {isDoctor ? appt.patient.name : appt.doctor.name}.</p>
        <div className="mt-3">
          <Field label="Note for the other person (optional)">
            <textarea className={inputCls} rows={2} maxLength={500} value={reason} onChange={(e) => setReason(e.target.value)} />
          </Field>
        </div>
      </Modal>

      <Modal open={modal === "complete"} onClose={() => setModal(null)} size="sm" title="Mark as completed?"
        footer={<>
          <Button variant="secondary" onClick={() => setModal(null)}>Not yet</Button>
          <Button icon={CheckCircle2} loading={busy}
            onClick={() => run(() => api.post(`/appointments/${appt.id}/complete`), "Marked completed and saved as a visit.")}>
            Mark completed
          </Button>
        </>}>
        <p className="text-sm text-ink-700">Confirm that you saw {appt.patient.name}. It will be saved as a visit with this patient.</p>
        <p className="mt-2 text-xs text-ink-500">Access to their records still needs the patient&apos;s own consent.</p>
      </Modal>

      <Modal open={modal === "noshow"} onClose={() => setModal(null)} size="sm" title="Mark as missed?"
        footer={<>
          <Button variant="secondary" onClick={() => setModal(null)}>Not yet</Button>
          <Button variant="danger" icon={UserX} loading={busy}
            onClick={() => run(() => api.post(`/appointments/${appt.id}/no-show`), "Marked as a no-show. The patient has been told.")}>
            Mark no-show
          </Button>
        </>}>
        <p className="text-sm text-ink-700">{appt.patient.name} didn&apos;t join the call. They&apos;ll be told and can book another time. This is not recorded as a visit.</p>
      </Modal>

      <Modal open={modal === "reschedule"} onClose={() => setModal(null)} size="lg" title="Pick a new time"
        footer={<>
          <Button variant="secondary" onClick={() => setModal(null)}>Cancel</Button>
          <Button icon={CalendarClock} loading={busy} disabled={!slot}
            onClick={() => run(() => api.patch(`/appointments/${appt.id}`, { start_at: slot.start_at }),
              isDoctor ? "Appointment moved. The patient has been notified." : "Reschedule requested. The doctor will confirm the new time.")}>
            {slot ? `Move to ${fmtTime(slot.start_at)}` : "Choose a time"}
          </Button>
        </>}>
        {modal === "reschedule" && <SlotPicker doctorId={appt.doctor.id} selected={slot} onSelect={setSlot} excludeStart={appt.start_at} />}
        {!isDoctor && (
          <p className="mt-3 text-xs text-ink-500">
            The doctor will need to confirm the new time. Your answers from booking move with the appointment.
            {appt.reschedule_until && ` You can change the time until ${formatDateTime(appt.reschedule_until)} (6 hours before the appointment).`}
          </p>
        )}
      </Modal>
    </article>
  );
}

function statusFor(appt) {
  return APPOINTMENT_STATUS[appt.status] || { label: appt.status, variant: "neutral" };
}

/** One plain-language line telling the viewer what happens next. */
function Hint({ appt, isDoctor }) {
  let text = null;
  let Icon = Clock;
  if (appt.status === "REQUESTED") text = isDoctor ? "Confirm to add it to your calendar, or pick another time." : "Waiting for the doctor to confirm. You'll get a notification.";
  else if (appt.can_complete) text = "This appointment has started. Mark it completed once you have seen the patient, or as missed.";
  else if (appt.status === "COMPLETED") {
    Icon = CheckCircle2;
    text = isDoctor ? "Completed and saved as a visit." : "Consultation completed.";
  }
  if (!text) return null;
  return <p className="mt-2 flex items-center gap-1.5 text-xs text-ink-500"><Icon size={13} className="shrink-0" /> {text}</p>;
}
