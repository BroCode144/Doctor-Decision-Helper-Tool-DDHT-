import { useState } from "react";
import { AlertTriangle, CalendarClock, CheckCircle2, Pill, ShieldAlert } from "lucide-react";
import { formatDate } from "../../lib/format";
import { Button, Card, EmptyState, StatusBadge, inputCls } from "../../components/ui";
import { Notice, Sparkline, TrendArrow } from "./parts";

export function Findings({ findings, onOpenDocument }) {
  return (
    <Card title="Key findings" subtitle="Latest results that the lab report itself marked as outside its reference range" padded={false}>
      {findings.length === 0 ? (
        <EmptyState icon={CheckCircle2} title="No flagged results" message="None of the values read from the reports is marked high or low." />
      ) : (
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-ink-100 text-sm">
            <thead>
              <tr className="text-left text-xs font-semibold tracking-wide text-ink-500 uppercase">
                <th className="px-5 py-3">Test</th><th className="px-3 py-3">Result</th><th className="px-3 py-3">Reference</th>
                <th className="px-3 py-3">Date</th><th className="px-3 py-3">Since earlier reports</th><th className="px-3 py-3" />
              </tr>
            </thead>
            <tbody className="divide-y divide-ink-100">
              {findings.map((f) => (
                <tr key={`${f.document_id}-${f.name}`}>
                  <td className="px-5 py-3 font-semibold text-ink-900">{f.label}</td>
                  <td className="px-3 py-3 whitespace-nowrap">
                    <span className="font-semibold text-ink-900">{f.value.toLocaleString()} {f.unit}</span>{" "}
                    <StatusBadge variant={f.flag === "CRITICAL" ? "danger" : "warning"} icon={false}>{f.flag}</StatusBadge>
                  </td>
                  <td className="px-3 py-3 text-ink-500">{f.reference || "not printed"}</td>
                  <td className="px-3 py-3 whitespace-nowrap text-ink-500">{formatDate(f.date)}</td>
                  <td className="px-3 py-3">{f.trend ? <TrendArrow direction={f.trend.direction} flag /> : <span className="text-xs text-ink-400">only one report</span>}</td>
                  <td className="px-3 py-3 text-right">
                    <button type="button" onClick={() => onOpenDocument(f.document_id)} className="text-xs font-semibold text-brand-700 hover:underline">View report</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Card>
  );
}

export function Trends({ trends }) {
  if (!trends.length) return null;
  return (
    <Card title="Trends" subtitle="Tests that appear in more than one report. Amber dots were flagged by the lab.">
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {trends.map((t) => {
          const first = t.points[0], last = t.points[t.points.length - 1];
          return (
            <div key={t.key} className="rounded-xl border border-ink-100 p-3">
              <div className="flex items-center justify-between gap-2">
                <p className="text-sm font-semibold text-ink-800">{t.label}</p>
                <TrendArrow direction={t.direction} flag={last.flag} />
              </div>
              <Sparkline points={t.points} unit={t.unit} label={t.label} />
              <p className="mt-1 flex items-center justify-between text-xs text-ink-500">
                <span>{first.value.toLocaleString()} <span className="text-ink-400">({formatDate(first.date)})</span></span>
                <span className="font-semibold text-ink-700">{last.value.toLocaleString()} {t.unit} <span className="font-normal text-ink-400">({formatDate(last.date)})</span></span>
              </p>
            </div>
          );
        })}
      </div>
    </Card>
  );
}

export function RecordOverview({ panels, followUp, unread }) {
  return (
    <Card title="What is on record" subtitle="When each group of tests was last done, from the reports on file">
      <ul className="grid gap-2 sm:grid-cols-2 lg:grid-cols-5">
        {panels.map((p) => (
          <li key={p.panel} className="rounded-xl bg-ink-50 px-3 py-2.5">
            <p className="text-xs font-semibold text-ink-500">{p.panel}</p>
            <p className="mt-0.5 text-sm font-semibold text-ink-900">{p.last_date ? formatDate(p.last_date) : "none on record"}</p>
            {p.months_ago !== null && <p className="text-xs text-ink-400">{p.months_ago} months ago</p>}
          </li>
        ))}
      </ul>
      {followUp.length > 0 && (
        <div className="mt-4 border-t border-ink-100 pt-3">
          <p className="mb-1.5 flex items-center gap-2 text-xs font-bold tracking-wider text-ink-400 uppercase"><CalendarClock size={14} /> Follow-up noted by doctors</p>
          <ul className="space-y-1 text-sm text-ink-700">
            {followUp.map((f) => <li key={f.date + f.reason}>{formatDate(f.date)}: {f.follow_up} <span className="text-ink-400">({f.reason})</span></li>)}
          </ul>
        </div>
      )}
      {unread.length > 0 && (
        <div className="mt-4">
          <Notice tone="warn" icon={AlertTriangle}>
            No lab values could be read from {unread.length} document{unread.length === 1 ? "" : "s"} (for example scans or unusual layouts):{" "}
            {unread.map((u) => u.title).join(", ")}. Open them to check by eye.
          </Notice>
        </div>
      )}
    </Card>
  );
}

export function MedicationSafety({ data, proposed, onProposedChange, onCheck, busy }) {
  const [text, setText] = useState(proposed.join(", "));
  const clear = data.interactions.length === 0 && data.duplicates.length === 0;
  return (
    <Card title="Medication safety" subtitle={`Checked against ${data.rules_in_database} well-established interactions from drug labels. Not an exhaustive database.`}>
      <div className="grid gap-5 lg:grid-cols-2">
        <div>
          <p className="mb-2 flex items-center gap-2 text-xs font-bold tracking-wider text-ink-400 uppercase"><Pill size={14} /> Medicines checked</p>
          {data.checked_medicines.length === 0 ? <p className="text-sm text-ink-500">No active medicines on record.</p> : (
            <ul className="flex flex-wrap gap-2">
              {data.checked_medicines.map((m) => (
                <li key={m.name} className={`rounded-lg px-2.5 py-1 text-sm font-medium ${m.status === "proposed" ? "bg-sky-50 text-sky-800 ring-1 ring-sky-200" : "bg-ink-100 text-ink-700"}`}>
                  {m.name}{m.status === "proposed" ? " (new)" : ""}
                </li>
              ))}
            </ul>
          )}
          {data.not_recognised.length > 0 && (
            <p className="mt-3 text-xs text-ink-500">Not in the checker&apos;s list, so not checked: {data.not_recognised.join(", ")}.</p>
          )}
          <label className="mt-4 block text-sm font-semibold text-ink-700" htmlFor="proposed">Thinking of adding a medicine? Check it against these</label>
          <div className="mt-1.5 flex gap-2">
            <input id="proposed" className={inputCls} placeholder="e.g. Clarithromycin 500 mg, Ibuprofen 400 mg" value={text} onChange={(e) => setText(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && onProposedChange(text)} maxLength={400} />
            <Button variant="secondary" loading={busy} onClick={() => { onProposedChange(text); onCheck?.(); }}>Check</Button>
          </div>
          <p className="mt-1 text-xs text-ink-400">Separate several names with commas. This checks interactions only; it does not suggest a medicine.</p>
        </div>

        <div className="space-y-3">
          {clear && (
            <Notice icon={CheckCircle2}>
              <p className="font-semibold">No listed interactions or duplicates.</p>
              <p className="mt-0.5 text-xs">That only means none of the {data.rules_in_database} listed pairs applies. {data.note}</p>
            </Notice>
          )}
          {data.interactions.map((i) => (
            <Notice key={i.drugs.join("+") + i.effect} tone={i.severity === "avoid" ? "danger" : "warn"} icon={ShieldAlert}>
              <p className="font-semibold">{i.drugs.join(" + ")} <span className="font-normal">({i.severity === "avoid" ? "avoid this combination" : "use caution"}){i.involves_proposed ? " · involves the new medicine" : ""}</span></p>
              <p className="mt-0.5">{i.effect}</p>
              <p className="mt-0.5 text-xs opacity-80">Source: {i.source}</p>
            </Notice>
          ))}
          {data.duplicates.map((d) => (
            <Notice key={d.drugs.join("+")} tone="warn" icon={AlertTriangle}>
              <p className="font-semibold">Possible duplicate: {d.drugs.join(", ")}</p>
              <p className="mt-0.5">{d.note}</p>
            </Notice>
          ))}
          {!clear && <p className="text-xs text-ink-400">{data.note}</p>}
        </div>
      </div>
    </Card>
  );
}
