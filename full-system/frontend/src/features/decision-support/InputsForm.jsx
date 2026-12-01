import { RefreshCw } from "lucide-react";
import { Button, Card, Field, Select, inputCls } from "../../components/ui";
import { Disclosure } from "./parts";

const YESNO = [{ value: "yes", label: "Yes" }, { value: "no", label: "No" }];

/** Doctor-entered details. Anything left blank is read from the record, or reported as missing. */
export default function InputsForm({ draft, setDraft, onApply, busy, missing, data }) {
  const set = (k) => (v) => setDraft((d) => ({ ...d, [k]: v?.target ? v.target.value : v }));
  const hl = (name) => (missing.has(name) ? "rounded-xl ring-2 ring-amber-300 ring-offset-4" : "");
  const sexKnown = !!data?.patient?.sex;
  const found = (name) => {
    for (const s of data?.scores || []) {
      const i = s.inputs.find((x) => x.name === name);
      if (i) return `${i.value}${i.unit ? " " + i.unit : ""} (${i.source})`;
    }
    return null;
  };
  return (
    <Card title="Values still needed" subtitle="Everything found in the record (reports, check-in vitals, prescriptions, the patient's booking answers) is already used and shown on the score cards below. Fill only the highlighted fields you have (e.g. an ECG done today), then Recalculate; anything left empty just means that score is not calculated."
      actions={<Button icon={RefreshCw} loading={busy} onClick={onApply}>Recalculate</Button>}>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className={hl("group")}>
          <Field label="Risk-equation group" hint="The 2013 guideline uses these two groups">
            <Select value={draft.group} onChange={set("group")} placeholder="Not set" options={[{ value: "white", label: "White or other" }, { value: "aa", label: "African American" }]} />
          </Field>
        </div>
        <div className={hl("smoker")}>
          <Field label="Current smoker" hint={found("smoker") ? `Now: ${found("smoker")}` : undefined}><Select value={draft.smoker} onChange={set("smoker")} placeholder="Not set" options={YESNO} /></Field>
        </div>
        <div className={hl("systolic_bp")}>
          <Field label="Systolic BP (mmHg)" hint={found("systolic_bp") ? `Now using ${found("systolic_bp")}` : "Not found in the notes"}>
            <input type="number" min="60" max="260" className={inputCls} value={draft.systolic_bp} onChange={set("systolic_bp")} placeholder="Leave blank to use the note" />
          </Field>
        </div>
        <div className={hl("creatinine_mg_dl")}>
          <Field label="Creatinine (mg/dL)" hint={found("creatinine") ? `Now using ${found("creatinine")}` : "None found in the reports"}>
            <input type="number" step="0.01" min="0.2" max="20" className={inputCls} value={draft.creatinine_mg_dl} onChange={set("creatinine_mg_dl")} />
          </Field>
        </div>
        <Field label="On blood-pressure medicine" hint={found("bp_treated") ? `Now: ${found("bp_treated")}` : undefined}>
          <Select value={draft.bp_treated} onChange={set("bp_treated")} placeholder="From prescriptions" options={YESNO} />
        </Field>
        <Field label="Diabetes" hint={found("diabetes") ? `Now: ${found("diabetes")}` : undefined}>
          <Select value={draft.diabetes} onChange={set("diabetes")} placeholder="From diagnoses" options={YESNO} />
        </Field>
        {(!sexKnown || data?.patient?.sex === "female") && (
          <div className={hl("sex")}>
            {!sexKnown ? (
              <Field label="Sex" hint="Not recorded in the profile">
                <Select value={draft.sex} onChange={set("sex")} placeholder="Not set" options={[{ value: "male", label: "Male" }, { value: "female", label: "Female" }]} />
              </Field>
            ) : (
              <Field label="Pregnant"><Select value={draft.pregnant} onChange={set("pregnant")} placeholder="Assume no" options={YESNO} /></Field>
            )}
          </div>
        )}
      </div>
      <p className="mt-6 mb-2 text-xs font-bold tracking-wider text-ink-400 uppercase">For the coronary artery disease risk</p>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className={hl("chest_pain_type")}>
          <Field label="Chest-pain type" hint={found("chest_pain_type") ? `Now: ${found("chest_pain_type")}` : undefined}>
            <Select value={draft.chest_pain_type} onChange={set("chest_pain_type")} placeholder="Not set" options={[
              { value: "1", label: "Typical angina" }, { value: "2", label: "Atypical angina" },
              { value: "3", label: "Non-anginal pain" }, { value: "4", label: "No chest pain" }]} />
          </Field>
        </div>
        <div className={hl("resting_ecg")}>
          <Field label="Resting ECG">
            <Select value={draft.resting_ecg} onChange={set("resting_ecg")} placeholder="Not set" options={[
              { value: "0", label: "Normal" }, { value: "1", label: "ST-T abnormality" }, { value: "2", label: "LV hypertrophy" }]} />
          </Field>
        </div>
        <div className={hl("fasting_sugar_over_120")}>
          <Field label="Fasting sugar > 120 mg/dL" hint={found("fbs") ? `Now: ${found("fbs")}` : undefined}>
            <Select value={draft.fasting_sugar_over_120} onChange={set("fasting_sugar_over_120")} placeholder="From lab reports" options={YESNO} />
          </Field>
        </div>
      </div>
      <div className="mt-4">
        <Disclosure title="Exercise test and scan results (optional: with all six, the heart risk is more accurate)">
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <Field label="Maximum heart rate"><input type="number" min="60" max="220" className={inputCls} value={draft.max_heart_rate} onChange={set("max_heart_rate")} /></Field>
            <Field label="Angina during exercise"><Select value={draft.exercise_angina} onChange={set("exercise_angina")} placeholder="Not set" options={YESNO} /></Field>
            <Field label="ST depression (mm)"><input type="number" step="0.1" min="0" max="7" className={inputCls} value={draft.st_depression} onChange={set("st_depression")} /></Field>
            <Field label="ST slope at peak">
              <Select value={draft.st_slope} onChange={set("st_slope")} placeholder="Not set" options={[{ value: "1", label: "Upsloping" }, { value: "2", label: "Flat" }, { value: "3", label: "Downsloping" }]} />
            </Field>
            <Field label="Vessels seen on fluoroscopy">
              <Select value={draft.fluoroscopy_vessels} onChange={set("fluoroscopy_vessels")} placeholder="Not set" options={["0", "1", "2", "3"].map((v) => ({ value: v, label: v }))} />
            </Field>
            <Field label="Thallium scan">
              <Select value={draft.thallium} onChange={set("thallium")} placeholder="Not set" options={[{ value: "3", label: "Normal" }, { value: "6", label: "Fixed defect" }, { value: "7", label: "Reversible defect" }]} />
            </Field>
          </div>
        </Disclosure>
      </div>
      <p className="mt-4 text-xs text-ink-400">What you enter here is used only for this calculation and is not saved to the patient&apos;s record.</p>
    </Card>
  );
}
