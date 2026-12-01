import { useAuth } from "../../context/contexts";
import { PageHeader } from "../../components/ui";
import HealthBackground from "../../features/records/HealthBackground";

export default function PatientHealthBackground() {
  const { user } = useAuth();
  return (
    <div className="space-y-5">
      <PageHeader title="Allergies and health history"
        subtitle="Tell your doctors about allergies, past operations and long-term conditions before your visit. If you have no allergies, say so with the button: an empty list is not the same as none." />
      <HealthBackground patientId={user.patient_id} viewerRole="PATIENT" />
    </div>
  );
}
