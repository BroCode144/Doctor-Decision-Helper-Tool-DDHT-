import { useState } from "react";
import {
  Activity,
  CalendarDays,
  ChevronUp,
  Maximize2,
  RefreshCw,
  ClipboardList,
  Eye,
  ExternalLink,
  FileImage,
  FileText,
  FlaskConical,
  HeartPulse,
  Pill,
  Scan,
  Stethoscope,
  Upload,
} from "lucide-react";
import { api, openDocumentFile } from "../../lib/api";
import { formatBytes, formatDate, formatDateTime, recordTypeLabel } from "../../lib/format";
import { useApi } from "../../hooks/useApi";
import DeleteUploadButton from "./DeleteUploadButton";
import DocumentPreview from "./DocumentPreview";
import { groupPrescriptions } from "../../lib/medical";
import { useToast } from "../../context/contexts";
import { AutoBadge, Button, EmptyState, ErrorState, Loading, Modal, StatusBadge, Table, Tabs } from "../../components/ui";
import { ContentCheck } from "./ContentCheck";

const KIND_ICON = {
  CONSULTATION: Stethoscope,
  DIAGNOSIS: HeartPulse,
  PRESCRIPTION: Pill,
  LAB_REPORT: FlaskConical,
  IMAGING: Scan,
  DISCHARGE_SUMMARY: ClipboardList,
  MEDICAL_HISTORY: ClipboardList,
  DOCUMENT_UPLOAD: Upload,
  OTHER: FileText,
};

// ---------------------------------------------------------------------------
export function DocumentViewer({ documentId, onClose }) {
  const { showToast } = useToast();
  const [reindexing, setReindexing] = useState(false);
  const [tab, setTab] = useState("file");
  const { data, loading, error, reload } = useApi(
    () => (documentId ? api.get(`/documents/${documentId}`, { include_text: true }) : Promise.resolve(null)),
    [documentId]
  );
  const reindex = async () => {
    setReindexing(true);
    try {
      const d = await api.post(`/documents/${documentId}/reindex`);
      showToast(d.index_status === "INDEXED" ? "Document re-indexed for AI search." : d.processing_message || "Re-indexing did not complete.", d.index_status === "INDEXED" ? "success" : "error");
      reload();
    } catch (e) {
      showToast(e.message, "error");
    } finally {
      setReindexing(false);
    }
  };
  const close = () => {
    setTab("file");
    onClose();
  };
  return (
    <Modal open={!!documentId} onClose={close} title={data?.title || "Document"} size="xl">
      {loading && <Loading />}
      <ErrorState error={error} />
      {data && (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <p className="flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-ink-500">
              <span className="inline-flex items-center gap-1.5"><FileText size={15} /> {data.document_type_label}</span>
              <span className="inline-flex items-center gap-1.5"><CalendarDays size={15} /> {formatDate(data.document_date)}</span>
              <span className="inline-flex items-center gap-1.5"><Upload size={15} /> {data.uploaded_by.name}</span>
            </p>
            <Tabs active={tab} onChange={setTab} tabs={[
              { value: "file", label: "Document" }, { value: "text", label: "Text" }, { value: "details", label: "Details" },
            ]} />
          </div>

          {tab === "file" && <DocumentPreview documentId={documentId} title={data.title} />}

          {tab === "text" && (
            <pre className="max-h-[65vh] overflow-auto rounded-xl bg-ink-50 p-4 font-sans text-sm whitespace-pre-wrap text-ink-800">
              {data.extracted_text || "No text could be read from this file (for example, a photo or a scanned page)."}
            </pre>
          )}

          {tab === "details" && (
            <div className="space-y-4">
              <dl className="grid grid-cols-2 gap-3 text-sm sm:grid-cols-3">
                {[
                  ["Document ID", data.id],
                  ["Record ID", data.record_id || "—"],
                  ["Type", data.document_type_label],
                  ["Document date", formatDate(data.document_date)],
                  ["Uploaded", formatDateTime(data.upload_date)],
                  ["Uploaded by", `${data.uploaded_by.name} (${data.uploader_role.toLowerCase()})`],
                  ["File", `${data.filename} · ${formatBytes(data.size_bytes)}`],
                  ["Pages", data.page_count ?? "—"],
                ].map(([k, v]) => (
                  <div key={k}>
                    <dt className="text-xs font-semibold text-ink-400 uppercase">{k}</dt>
                    <dd className="mt-0.5 break-words text-ink-800">{v}</dd>
                  </div>
                ))}
              </dl>
              <div className="flex flex-wrap gap-2">
                <AutoBadge value={data.processing_status} />
                <StatusBadge variant="neutral">Extraction: {data.extraction_status.toLowerCase()}</StatusBadge>
                <StatusBadge variant="neutral">Index: {data.index_status.toLowerCase()}</StatusBadge>
                <ContentCheck doc={data} />
              </div>
              {data.processing_message && <p className="rounded-xl bg-amber-50 px-3 py-2 text-sm text-amber-800">{data.processing_message}</p>}
              {data.index_status === "FAILED" && (
                <Button size="sm" variant="secondary" icon={RefreshCw} loading={reindexing} onClick={reindex}>Retry AI indexing</Button>
              )}
            </div>
          )}
        </div>
      )}
    </Modal>
  );
}

// ---------------------------------------------------------------------------
export function RecordsTable({ records, onView, statusActions }) {
  return (
    <Table
      rows={records}
      empty={<EmptyState title="No medical records" message="Records will appear here as they are added." icon={FileText} />}
      columns={[
        { key: "record_date", header: "Date", render: (r) => formatDate(r.record_date) },
        { key: "record_type", header: "Type", render: (r) => r.record_type_label },
        {
          key: "title", header: "Record",
          render: (r) => (
            <div>
              <p className="font-semibold text-ink-900">{r.title}</p>
              {r.description && <p className="text-xs text-ink-500">{r.description}</p>}
              <p className="text-[11px] text-ink-400">{r.id}</p>
            </div>
          ),
        },
        { key: "doctor", header: "Doctor / Hospital", render: (r) => <span className="text-xs">{r.doctor?.name || "—"}<br />{r.hospital?.name || ""}</span> },
        { key: "status", header: "Status", render: (r) => <AutoBadge value={r.status} /> },
        {
          key: "actions", header: "",
          render: (r) => (
            <div className="flex flex-wrap justify-end gap-1.5">
              {r.document_ids?.[0] && onView && (
                <Button size="sm" variant="secondary" icon={Eye} onClick={() => onView(r.document_ids[0])}>
                  Document
                </Button>
              )}
              {statusActions?.(r)}
            </div>
          ),
        },
      ]}
    />
  );
}

export function DocumentsTable({ documents, onView, onDeleted }) {
  const { showToast } = useToast();
  return (
    <Table
      rows={documents}
      empty={<EmptyState title="No documents" message="Uploaded documents will appear here." icon={FileText} />}
      columns={[
        { key: "document_date", header: "Date", render: (d) => formatDate(d.document_date) },
        {
          key: "title", header: "Document",
          render: (d) => (
            <div className="flex items-start gap-2">
              {d.mime_type.startsWith("image/") ? <FileImage size={16} className="mt-0.5 text-ink-400" /> : <FileText size={16} className="mt-0.5 text-ink-400" />}
              <div>
                <p className="font-semibold text-ink-900">{d.title}</p>
                <p className="text-[11px] text-ink-400">{d.id} · {d.filename} · {formatBytes(d.size_bytes)}</p>
              </div>
            </div>
          ),
        },
        { key: "type", header: "Type", render: (d) => d.document_type_label },
        { key: "by", header: "Uploaded by", render: (d) => <span className="text-xs">{d.uploaded_by.name}<br /><span className="text-ink-400">{d.uploader_role.toLowerCase()}</span></span> },
        { key: "status", header: "Processing", render: (d) => <span className="flex flex-wrap gap-1"><AutoBadge value={d.processing_status} /><ContentCheck doc={d} /></span> },
        {
          key: "actions", header: "",
          render: (d) => (
            <div className="flex justify-end gap-1.5">
              <Button size="sm" variant="secondary" icon={Eye} onClick={() => onView(d.id)}>View</Button>
              <Button size="sm" variant="ghost" icon={ExternalLink} aria-label="Open file"
                onClick={() => openDocumentFile(d.id).catch((e) => showToast(e.message, "error"))} />
              <DeleteUploadButton documentId={d.id} title={d.title} uploadedByUserId={d.uploaded_by.id}
                deletableUntil={d.deletable_until} onDeleted={onDeleted} />
            </div>
          ),
        },
      ]}
    />
  );
}

// ---------------------------------------------------------------------------
export function Timeline({ events, onOpenDocument }) {
  if (!events?.length) return <EmptyState title="No timeline events" message="Consultations, diagnoses, prescriptions, reports and uploads will appear here." icon={Activity} />;
  return (
    <ol className="relative space-y-5 border-l-2 border-ink-100 pl-6">
      {events.map((e) => {
        const Icon = KIND_ICON[e.kind] || FileText;
        return (
          <li key={`${e.kind}-${e.id}`} className="relative">
            <span className="absolute top-0.5 -left-[35px] flex h-7 w-7 items-center justify-center rounded-full bg-brand-50 text-brand-700 ring-4 ring-white">
              <Icon size={14} />
            </span>
            <div className="rounded-xl border border-ink-100 bg-white p-4">
              <div className="flex flex-wrap items-center gap-2">
                <p className="text-xs font-semibold text-brand-700">{formatDate(e.date)}</p>
                <StatusBadge variant="neutral" icon={false}>{recordTypeLabel(e.kind) === e.kind ? e.kind.replaceAll("_", " ").toLowerCase() : recordTypeLabel(e.kind)}</StatusBadge>
              </div>
              <p className="mt-1 font-semibold text-ink-900">{e.title}</p>
              {e.description && <p className="mt-0.5 text-sm text-ink-600">{e.description}</p>}
              <p className="mt-1 text-xs text-ink-400">{[e.doctor, e.hospital].filter(Boolean).join(" · ")}{e.record_id ? ` · ${e.record_id}` : ""}</p>
              {e.document_id && onOpenDocument && (
                <button type="button" onClick={() => onOpenDocument(e.document_id)} className="mt-2 text-xs font-semibold text-brand-700 hover:underline">
                  View document {e.document_id}
                </button>
              )}
            </div>
          </li>
        );
      })}
    </ol>
  );
}

export function DiagnosisList({ items }) {
  return (
    <Table rows={items} empty={<EmptyState title="No diagnoses recorded" icon={HeartPulse} />} columns={[
      { key: "date", header: "Date", render: (x) => formatDate(x.date) },
      { key: "condition", header: "Documented diagnosis", render: (x) => <><p className="font-semibold text-ink-900">{x.condition}</p><p className="text-xs text-ink-500">{x.notes}</p></> },
      { key: "doctor", header: "Doctor", render: (x) => x.doctor?.name || "—" },
      { key: "status", header: "Status", render: (x) => <StatusBadge variant="neutral">{x.status}</StatusBadge> },
    ]} />
  );
}

export function MedicineRow({ m, compact, note }) {
  const active = m.status === "Active";
  return (
    <li className="flex items-start gap-3 py-3">
      <span className={`mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg ${active ? "bg-green-50 text-green-700" : "bg-ink-100 text-ink-400"}`}>
        <Pill size={16} />
      </span>
      <div className="min-w-0 flex-1">
        <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
          <p className="font-semibold text-ink-900">{m.medication}</p>
          {!compact && <StatusBadge variant={active ? "success" : "neutral"}>{active ? "Taking now" : m.status}</StatusBadge>}
        </div>
        {m.dosage && <p className="mt-0.5 text-sm text-ink-700">{m.dosage}</p>}
        {m.instructions && !compact && <p className="mt-0.5 text-sm text-ink-500">{m.instructions}</p>}
        {note && <p className="mt-1 text-xs text-ink-400">{note}</p>}
      </div>
    </li>
  );
}

export function PrescriptionList({ items }) {
  const groups = groupPrescriptions(items);
  if (!groups.length) return <EmptyState title="No prescriptions yet" message="Medicines your doctors prescribe will appear here." icon={Pill} />;
  return (
    <div className="divide-y divide-ink-100">
      {groups.map((g) => {
        const active = g.medicines.filter((m) => m.status === "Active").length;
        return (
          <section key={g.key} className="p-5">
            <header className="flex flex-wrap items-start justify-between gap-3">
              <div className="flex items-start gap-3">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-700"><ClipboardList size={18} /></span>
                <div>
                  <p className="font-display font-bold text-ink-900">Prescription · {formatDate(g.date)}</p>
                  <p className="text-sm text-ink-500">{g.doctor?.name || "Doctor not recorded"}{g.doctor?.specialization ? ` · ${g.doctor.specialization}` : ""}</p>
                </div>
              </div>
              <p className="text-sm text-ink-500">
                {g.medicines.length} medicine{g.medicines.length === 1 ? "" : "s"}
                {active > 0 && <span className="font-semibold text-green-700"> · {active} still taking</span>}
              </p>
            </header>
            <ul className="mt-2 divide-y divide-ink-100 sm:ml-13">
              {g.medicines.map((m) => <MedicineRow key={m.id} m={m} />)}
            </ul>
          </section>
        );
      })}
    </div>
  );
}

/** Lab reports and scans, each with its document shown on the page. */
export function TestReportList({ records, onView }) {
  const [openId, setOpenId] = useState(null);
  const reports = (records || []).filter((r) => ["LAB_REPORT", "IMAGING"].includes(r.record_type));
  if (!reports.length) return <EmptyState title="No test reports yet" message="Blood tests, scans and other reports appear here once they are uploaded." icon={FlaskConical} />;
  return (
    <ul className="divide-y divide-ink-100">
      {reports.map((r) => {
        const docId = r.document_ids?.[0];
        const Icon = r.record_type === "IMAGING" ? Scan : FlaskConical;
        const open = openId === r.id;
        return (
          <li key={r.id} className="p-5">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="flex min-w-0 items-start gap-3">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-sky-50 text-sky-700"><Icon size={18} /></span>
                <div className="min-w-0">
                  <p className="font-semibold text-ink-900">{r.title}</p>
                  <p className="text-sm text-ink-500">
                    {r.record_type_label} · {formatDate(r.record_date)}{r.hospital?.name ? ` · ${r.hospital.name}` : ""}
                  </p>
                  {r.description && <p className="mt-1 text-sm text-ink-600">{r.description}</p>}
                </div>
              </div>
              <div className="flex items-center gap-2">
                {r.status !== "ACTIVE" && <AutoBadge value={r.status} />}
                {docId ? (
                  <>
                    <Button size="sm" variant={open ? "secondary" : "primary"} icon={open ? ChevronUp : Eye} onClick={() => setOpenId(open ? null : r.id)}>
                      {open ? "Hide report" : "View report"}
                    </Button>
                    {onView && <Button size="sm" variant="ghost" icon={Maximize2} aria-label="Open in a larger window" onClick={() => onView(docId)} />}
                  </>
                ) : (
                  <span className="text-xs text-ink-400">No file attached</span>
                )}
              </div>
            </div>
            {open && docId && <div className="mt-4"><DocumentPreview documentId={docId} title={r.title} height="75vh" /></div>}
          </li>
        );
      })}
    </ul>
  );
}

export function ConsultationList({ items }) {
  if (!items?.length) return <EmptyState title="No consultations recorded" icon={Stethoscope} />;
  return (
    <div className="space-y-3">
      {items.map((c) => (
        <div key={c.id} className="rounded-xl border border-ink-100 p-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <p className="font-semibold text-ink-900">{c.reason}</p>
            <span className="text-xs font-semibold text-brand-700">{formatDate(c.date)}</span>
          </div>
          <p className="mt-1 text-sm text-ink-600">{c.notes}</p>
          <p className="mt-2 text-xs text-ink-400">{c.doctor?.name} · {c.hospital?.name} · Follow-up: {c.follow_up || "—"} · {c.id}</p>
        </div>
      ))}
    </div>
  );
}
