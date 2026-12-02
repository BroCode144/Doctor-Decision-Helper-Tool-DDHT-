import { useAuth } from "../../context/contexts";
import { api } from "../../lib/api";
import { formatBytes, formatDateTime } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import { AutoBadge, Card, ErrorState, Loading, PageHeader, StatusBadge, Table } from "../../components/ui";
import UploadForm from "../../features/records/UploadForm";
import DeleteUploadButton from "../../features/records/DeleteUploadButton";

export default function AdminUploads() {
  const { user } = useAuth();
  const { data, loading, error, reload } = useApi(async () => {
    const [uploads, patients] = await Promise.all([api.get("/admin/uploads"), api.get("/patients")]);
    return { uploads, patients };
  }, []);
  const canPatientDocs = user.admin?.can_manage_patient_documents;

  return (
    <div className="space-y-6">
      <PageHeader title="Uploads" subtitle="Upload administrative documents, or patient documents with explicit permission and a justification. All uploads are audit-logged." />
      <Card title="Upload a document"
        subtitle={canPatientDocs ? "Your account has permission to upload patient documents (justification required)." : "Your account can upload administrative documents only; patient document uploads will be rejected by the server."}>
        <UploadForm mode="admin" patientOptions={(data?.patients || []).map((p) => ({ value: p.id, label: `${p.name} (${p.id})` }))} onUploaded={reload} />
      </Card>
      <Card title="Upload activity" subtitle="Metadata only — administrators cannot open patient medical document contents." padded={false}>
        {loading && <Loading />}
        <div className="p-4"><ErrorState error={error} onRetry={reload} /></div>
        {data && (
          <Table rows={data.uploads} columns={[
            { key: "upload_date", header: "Uploaded", render: (d) => <span className="text-xs">{formatDateTime(d.upload_date)}</span> },
            { key: "title", header: "Document", render: (d) => <><p className="font-semibold text-ink-900">{d.title}</p><p className="text-[11px] text-ink-400">{d.id} · {d.document_type_label} · {formatBytes(d.size_bytes)}</p></> },
            { key: "category", header: "Category", render: (d) => <StatusBadge variant="neutral" icon={false}>{d.category}</StatusBadge> },
            { key: "patient_id", header: "Patient", render: (d) => d.patient_id || "—" },
            { key: "by", header: "Uploaded by", render: (d) => <span className="text-xs">{d.uploaded_by.name}<br /><span className="text-ink-400">{d.uploader_role.toLowerCase()}</span></span> },
            { key: "status", header: "Processing", render: (d) => <AutoBadge value={d.processing_status} /> },
            { key: "actions", header: "", render: (d) => (
              <DeleteUploadButton documentId={d.id} title={d.title} uploadedByUserId={d.uploaded_by.id}
                deletableUntil={d.deletable_until} onDeleted={reload} />
            ) },
          ]} />
        )}
      </Card>
    </div>
  );
}
