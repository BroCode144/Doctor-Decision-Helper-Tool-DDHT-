import { Fragment } from "react";

/*
 * Minimal, safe Markdown renderer for AI answers. It never injects HTML:
 * everything becomes React elements. Supports headings, bullet / numbered
 * lists, tables, **bold**, citation chips ([S1] / [S1, S2]) and the
 * DOCUMENTED / INFERRED / NOT AVAILABLE labels required by the AI rules.
 */

const TOKEN_RE = /(\*\*[^*]+\*\*|\[S\d+(?:\s*,\s*S\d+)*\]|INFERRED \/ NOT AVAILABLE|NOT AVAILABLE|DOCUMENTED|INFERRED)/g;

function Label({ kind }) {
  const cls = kind === "DOCUMENTED" ? "bg-green-50 text-green-700 ring-green-200" : "bg-amber-50 text-amber-700 ring-amber-200";
  return <span className={`mx-0.5 inline-block rounded-md px-1.5 py-px align-middle text-[10px] font-bold tracking-wide ring-1 ring-inset ${cls}`}>{kind}</span>;
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

export function Inline({ text, onCite, sourceIndex }) {
  const dated = text.match(/^(\d{4})-(\d{2})-(\d{2}):?\s+(.*)$/);
  if (dated) {
    const label = `${Number(dated[3])} ${MONTHS[Number(dated[2]) - 1] || dated[2]} ${dated[1]}`;
    return (
      <>
        <span className="mr-1.5 inline-block rounded-md bg-ink-100 px-1.5 py-px align-middle text-[11px] font-semibold whitespace-nowrap text-ink-600">{label}</span>
        <Inline text={dated[4]} onCite={onCite} sourceIndex={sourceIndex} />
      </>
    );
  }
  // "[S1], [S2]" -> "[S1, S2]" so grouped citations render as one cluster.
  const normalized = text.replace(/\]\s*,\s*\[(?=S\d)/g, ", ").replace(/^DOCUMENTED:\s*/, "DOCUMENTED ");
  const parts = normalized.split(TOKEN_RE);
  return parts.map((part, idx) => {
    if (!part) return null;
    if (part.startsWith("**") && part.endsWith("**")) return <strong key={idx} className="font-semibold text-ink-900">{part.slice(2, -2)}</strong>;
    if (/^\[S\d+/.test(part)) {
      const refs = part.match(/S\d+/g);
      return (
        <span key={idx} className="ml-0.5 inline-flex gap-0.5 align-middle">
          {refs.map((r) => {
            const s = sourceIndex?.[r];
            return (
              <button key={r} type="button" onClick={() => onCite?.(r)} title={s ? `${s.record_type_label} · ${s.date} · ${s.title}` : r}
                className="rounded-md bg-brand-100 px-1.5 py-px text-[10px] font-bold text-brand-700 hover:bg-brand-600 hover:text-white">
                {r}
              </button>
            );
          })}
        </span>
      );
    }
    if (["DOCUMENTED", "INFERRED", "NOT AVAILABLE", "INFERRED / NOT AVAILABLE"].includes(part)) return <Label key={idx} kind={part} />;
    return <Fragment key={idx}>{part}</Fragment>;
  });
}

export function Blocks({ blocks, onCite, sourceIndex }) {
  const inl = (t) => <Inline text={t} onCite={onCite} sourceIndex={sourceIndex} />;
  return (
    <div className="space-y-3 text-sm leading-relaxed text-ink-700">
      {blocks.map((b, i) => {
        if (b.type === "h") return <p key={i} className="pt-1 font-display text-sm font-bold text-ink-900">{inl(b.text)}</p>;
        if (b.type === "p") return <p key={i}>{inl(b.text)}</p>;
        if (b.type === "ul" || b.type === "ol") {
          return (
            <ul key={i} className="space-y-1.5">
              {b.items.map((it, j) => (
                <li key={j} className="flex gap-2">
                  <span className="mt-[7px] h-1.5 w-1.5 shrink-0 rounded-full bg-brand-400" aria-hidden="true" />
                  <span className="min-w-0">{b.type === "ol" && <span className="mr-1 font-semibold text-ink-500">{j + 1}.</span>}{inl(it)}</span>
                </li>
              ))}
            </ul>
          );
        }
        if (b.type === "table") {
          const [head, ...rows] = b.rows;
          return (
            <div key={i} className="overflow-x-auto rounded-xl border border-ink-100">
              <table className="min-w-full text-sm">
                <thead className="bg-ink-50">
                  <tr>{head.map((c, j) => <th key={j} className="px-3 py-2 text-left text-xs font-semibold text-ink-500 uppercase">{inl(c)}</th>)}</tr>
                </thead>
                <tbody className="divide-y divide-ink-100">
                  {rows.map((r, j) => (
                    <tr key={j}>{r.map((c, k) => <td key={k} className={`px-3 py-2 ${k === 0 ? "font-semibold text-ink-900" : ""}`}><ChangeCell text={c} render={inl} /></td>)}</tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }
        return null;
      })}
    </div>
  );
}

function ChangeCell({ text, render }) {
  const t = text.toLowerCase();
  const tone = /^(decreased|lower|down|↓)/.test(t) ? "text-sky-700" : /^(increased|higher|up|↑)/.test(t) ? "text-red-700" : /^(unchanged|same|no change)/.test(t) ? "text-ink-400" : "";
  return <span className={tone ? `font-semibold ${tone}` : ""}>{render(text)}</span>;
}
