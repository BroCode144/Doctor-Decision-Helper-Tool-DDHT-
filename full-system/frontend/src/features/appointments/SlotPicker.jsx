import { useMemo, useRef, useState } from "react";
import { CalendarX2, ChevronLeft, ChevronRight, Clock } from "lucide-react";
import { api } from "../../lib/api";
import { fmtDay, fmtTime, localDayKey, viewerTimeZone } from "../../lib/time";
import { useApi } from "../../hooks/useApi";
import { EmptyState, ErrorState, Loading } from "../../components/ui";

/** Free slots for one doctor, grouped by day in the viewer's time zone. */
export default function SlotPicker({ doctorId, selected, onSelect, excludeStart }) {
  const { data, loading, error, reload } = useApi(() => api.get(`/doctors/${doctorId}/availability`), [doctorId]);
  const days = useMemo(() => {
    const map = new Map();
    for (const s of data?.slots || []) {
      if (s.start_at === excludeStart) continue;
      const key = localDayKey(s.start_at);
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(s);
    }
    return [...map.entries()];
  }, [data, excludeStart]);
  const [day, setDay] = useState(null);
  const strip = useRef(null);
  const scroll = (dir) => strip.current?.scrollBy({ left: dir * 300, behavior: "smooth" });
  const activeDay = day && days.some(([k]) => k === day) ? day : days[0]?.[0];
  const daySlots = days.find(([k]) => k === activeDay)?.[1] || [];

  if (loading) return <Loading label="Loading free times…" />;
  if (error) return <ErrorState error={error} onRetry={reload} />;
  if (!days.length) {
    return <EmptyState icon={CalendarX2} title="No free times" message={`This doctor has no free slots in the next ${data?.booking_window_days ?? 30} days.`} />;
  }
  return (
    <div className="space-y-4">
      <div>
        <div className="mb-2 flex items-center justify-between gap-2">
          <p className="text-xs font-semibold tracking-wide text-ink-500 uppercase">Choose a day</p>
          <div className="flex gap-1.5">
            <button type="button" aria-label="Earlier days" onClick={() => scroll(-1)}
              className="rounded-lg border border-ink-200 bg-white p-1 text-ink-600 hover:bg-ink-50"><ChevronLeft size={16} /></button>
            <button type="button" aria-label="Later days" onClick={() => scroll(1)}
              className="rounded-lg border border-ink-200 bg-white p-1 text-ink-600 hover:bg-ink-50"><ChevronRight size={16} /></button>
          </div>
        </div>
        {/* the days scroll sideways inside this row (arrows, swipe or trackpad); the right edge fades to show there are more */}
        <div ref={strip} role="listbox" aria-label="Available days"
          className="flex gap-2 overflow-x-auto p-0.5 pb-1 [scrollbar-width:none] [mask-image:linear-gradient(to_right,black_88%,transparent)] [&::-webkit-scrollbar]:hidden">
          {days.map(([key, list]) => {
            const on = key === activeDay;
            return (
              <button key={key} type="button" role="option" aria-selected={on} onClick={() => setDay(key)}
                className={`shrink-0 rounded-xl border px-3 py-2 text-left transition-colors ${on ? "border-brand-500 bg-brand-50 text-brand-800" : "border-ink-200 bg-white text-ink-700 hover:border-brand-300"}`}>
                <span className="block text-sm font-semibold">{fmtDay(list[0].start_at)}</span>
                <span className="block text-xs text-ink-500">{list.length} free</span>
              </button>
            );
          })}
        </div>
      </div>
      <div>
        <p className="mb-2 flex items-center gap-1.5 text-xs font-semibold tracking-wide text-ink-500 uppercase"><Clock size={13} /> Choose a time</p>
        <div className="grid grid-cols-2 gap-2 sm:grid-cols-4" role="listbox" aria-label="Available times">
          {daySlots.map((s) => {
            const on = selected?.start_at === s.start_at;
            return (
              <button key={s.start_at} type="button" role="option" aria-selected={on} onClick={() => onSelect(s)}
                className={`rounded-xl border px-2 py-2 text-sm font-semibold transition-colors ${on ? "border-brand-600 bg-brand-600 text-white" : "border-ink-200 bg-white text-ink-700 hover:border-brand-400 hover:bg-brand-50"}`}>
                {fmtTime(s.start_at)}
              </button>
            );
          })}
        </div>
        <p className="mt-2 text-xs text-ink-400">Times are shown in your time zone ({viewerTimeZone()}).</p>
      </div>
    </div>
  );
}
