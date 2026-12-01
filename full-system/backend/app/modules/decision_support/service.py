"""Builds the Decision Support view for ONE authorized patient.

Only data returned by the existing, access-checked patient_data helpers is used (restricted records stay hidden).
Numbers come from the report text (labs.py) and published formulas (scores.py). Nothing here calls an LLM; the
optional AI paragraph is produced separately by explain.py from the finished result.
"""

import re
from datetime import date, datetime, timezone

from sqlalchemy.orm import Session

from app.modules.decision_support import heart_model
from app.modules.decision_support import labs
from app.modules.decision_support import medsafety
from app.modules.decision_support import scores
from app.modules.decision_support.scores import NotApplicable
from app.modules.booking import intake
from app.modules.booking import questionnaire
from app.modules.records import patient_data as pdata
from app.shared.access_control import AuthorizedPatientContext

ASCVD_HISTORY = re.compile(r"myocardial infarction|\bmi\b|angina|coronary|stroke|transient ischemic|peripheral arter|heart attack", re.I)
BP_NOTE = re.compile(r"\bBP\s*[:\-]?\s*(\d{2,3})\s*/\s*(\d{2,3})", re.I)
BP_CLASSES = {"acei", "arb", "thiazide", "ccb", "ccb_rate", "beta_blocker", "loop", "k_sparing"}
CP_OPTIONS = [{"value": 1, "label": "Typical angina"}, {"value": 2, "label": "Atypical angina"},
              {"value": 3, "label": "Non-anginal pain"}, {"value": 4, "label": "No chest pain (asymptomatic)"}]
ECG_OPTIONS = [{"value": 0, "label": "Normal"}, {"value": 1, "label": "ST-T wave abnormality"},
               {"value": 2, "label": "Left ventricular hypertrophy"}]
# doctor input name -> model input name (all six are needed for the exercise-test variant)
EXERCISE_INPUTS = {"max_heart_rate": "thalach", "exercise_angina": "exang", "st_depression": "oldpeak", "st_slope": "slope",
                   "fluoroscopy_vessels": "ca", "thallium": "thal"}
GROUP_OPTIONS = [{"value": "white", "label": "White or other"}, {"value": "aa", "label": "African American"}]


def _age(dob: date | None, today: date) -> int | None:
    if not dob:
        return None
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))


def _months(d: date | None, today: date) -> float | None:
    return round((today - d).days / 30.4, 1) if d else None


class Analysis:
    def __init__(self, db: Session, ctx: AuthorizedPatientContext, inputs: dict):
        self.today = datetime.now(timezone.utc).date()
        self.db, self.ctx = db, ctx
        self.inputs = inputs
        self.patient = pdata.get_patient(db, ctx)
        self.documents = pdata.list_documents(db, ctx)
        self.diagnoses = pdata.list_diagnoses(db, ctx)
        self.prescriptions = pdata.list_prescriptions(db, ctx)
        self.consultations = pdata.list_consultations(db, ctx)

        self.values: list[labs.LabValue] = []
        self.unread_documents: list[dict] = []
        for d in self.documents:
            found = labs.parse_report(d.extracted_text, document_id=d.id, document_title=d.title, fallback_date=d.document_date)
            self.values += found
            if not found:
                self.unread_documents.append({"document_id": d.id, "title": d.title,
                                              "reason": "no lab values could be read from this document's text"})
        self.latest = labs.latest_by_key(self.values)

        self.answers = questionnaire.latest(db, ctx.patient_id)  # the patient's booking answers (last 12 months)
        a = self.answers
        self.ans_src = f"patient's answer when booking ({a.created_at.date().isoformat()})" if a else None

        self.age = _age(self.patient.date_of_birth, self.today)
        g = (self.patient.gender or "").strip().lower()
        self.sex = "male" if g in ("male", "m") else "female" if g in ("female", "f") else None
        self.sex_source = "patient profile"
        if self.sex is None and inputs.get("sex"):
            self.sex, self.sex_source = inputs["sex"], "entered by doctor"
        elif self.sex is None and a and a.sex:
            self.sex, self.sex_source = a.sex, self.ans_src

        self.current_meds = [p.medication for p in self.prescriptions if p.status == "Active"]
        ings = [medsafety.ingredient(m) for m in self.current_meds]
        classes = set().union(*[medsafety.CLASSES.get(i, set()) for i in ings if i]) if ings else set()
        self.on_bp_drug = bool(classes & BP_CLASSES)
        self.on_statin = "statin" in classes

    # -- helpers -----------------------------------------------------------------------------------
    def _lab(self, key: str, *, label: str | None = None, to: str | None = None):
        """(value in the unit the formulas need, input description) or (None, None)."""
        v = self.latest.get(key)
        if v is None:
            return None, None
        try:
            if key == "platelets":
                val = labs.platelets_10e9_l(v.value, v.unit)
                unit = "x10^9/L"
            else:
                val, _ = labs.to_canonical(key, v.value, v.unit)
                unit = labs.TESTS[key][1]
        except ValueError:
            return None, None
        desc = {"name": key, "label": label or labs.TESTS[key][0], "value": round(val, 2), "unit": unit,
                "source": "lab report", "date": v.date.isoformat() if v.date else None,
                "months_ago": _months(v.date, self.today), "document_id": v.document_id}
        return val, desc

    def _bp_from_notes(self):
        """Newest systolic BP: check-in vitals (at most 90 days old) or the latest consultation note."""
        note = None
        for c in self.consultations:  # newest first
            m = BP_NOTE.search(c.notes or "")
            if m:
                note = (float(m.group(1)), {"date": c.consultation_date.isoformat(), "record_id": c.record_id,
                                            "source": "latest consultation note"})
                break
        v = intake.latest_vitals(self.db, self.ctx.patient_id)
        if v is not None and v.systolic_bp is not None:
            when = v.measured_at.date()
            if note is None or when >= date.fromisoformat(note[1]["date"]):
                who = "reception" if v.recorded_by_role == "RECEPTION" else v.recorded_by_role.lower()
                return float(v.systolic_bp), {"date": when.isoformat(), "record_id": None,
                                              "source": f"vitals measured at check-in ({who})"}
        return note if note else (None, None)

    def _bp_treated(self):
        """Doctor's entry, else prescriptions, else the patient's answer."""
        if self.inputs.get("bp_treated") is not None:
            return self.inputs["bp_treated"], "entered by doctor"
        if self.on_bp_drug:
            return True, "active prescriptions"
        a = self.answers
        if a and a.bp_medicine == "yes":
            return True, f"{self.ans_src} (no blood-pressure prescription in the records)"
        if a and a.bp_medicine == "no":
            return False, f"no blood-pressure medicine in prescriptions; {self.ans_src}: no"
        return False, "active prescriptions (no blood-pressure medicine found)"

    def _diabetes(self):
        """Doctor's entry, else a diagnosis record, else the patient's answer."""
        if self.inputs.get("diabetes") is not None:
            return self.inputs["diabetes"], "entered by doctor"
        drec = [d for d in self.diagnoses if re.search(r"diabet", d.condition or "", re.I)]
        if drec:
            return True, f"diagnosis record ({drec[0].condition})"
        a = self.answers
        if a and a.diabetes == "yes":
            return True, f"{self.ans_src} (no diabetes diagnosis in the records yet)"
        if a and a.diabetes == "no":
            return False, f"no diabetes diagnosis in the records; {self.ans_src}: no"
        return False, "no diabetes diagnosis in the records"

    @staticmethod
    def _card(id_, title, measures, formula, reference, limitation):
        return {"id": id_, "title": title, "measures": measures, "formula": formula, "reference": reference,
                "limitation": limitation, "status": "needs_input", "result": None, "inputs": [], "missing": [], "warnings": []}

    def _need(self, card, name, label, kind, options=None, hint=None):
        card["missing"].append({"name": name, "label": label, "type": kind, "options": options, "hint": hint})

    # -- scores ------------------------------------------------------------------------------------
    def ascvd(self) -> dict:
        c = self._card(
            "ascvd_10y", "10-year heart attack / stroke risk (ASCVD)",
            "Estimated chance of a first heart attack or stroke within 10 years, for adults 40-79 without known cardiovascular disease.",
            "2013 ACC/AHA Pooled Cohort Equations", "Goff DC Jr et al., Circulation 2014;129(25 Suppl 2):S49-S73",
            "Built on older US cohorts; known to overestimate risk in some modern populations. Not for people with known ASCVD, and it "
            "assumes cholesterol measured without statin treatment.")
        hist = [d for d in self.diagnoses if ASCVD_HISTORY.search(d.condition or "")]
        if hist:
            c["status"] = "not_applicable"
            c["warnings"].append(f"A recorded diagnosis ({hist[0].condition}) suggests existing cardiovascular disease; this equation is for primary prevention.")
            return c
        lo, hi = scores.PCE_RANGES["age"]
        if self.age is not None and not lo <= self.age <= hi:
            c["status"] = "not_applicable"
            c["warnings"].append(f"The patient is {self.age}. This equation is validated for ages {lo}-{hi}, so no estimate is given. "
                                 "(Younger adults are usually assessed with lifetime-risk approaches instead.)")
            return c
        inp, ok = c["inputs"], True
        if self.age is None:
            ok = False; self._need(c, "dob", "Date of birth is missing in the profile", "info")
        else:
            inp.append({"name": "age", "label": "Age", "value": self.age, "unit": "years", "source": "patient profile"})
        if self.sex is None:
            ok = False; self._need(c, "sex", "Sex", "choice", [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}])
        else:
            inp.append({"name": "sex", "label": "Sex", "value": self.sex, "unit": "", "source": self.sex_source})
        tc, d1 = self._lab("total_cholesterol")
        hdl, d2 = self._lab("hdl")
        for val, desc, name, label in ((tc, d1, "total_cholesterol", "Total cholesterol"), (hdl, d2, "hdl", "HDL cholesterol")):
            if desc:
                inp.append(desc)
            else:
                ok = False; self._need(c, name, f"{label} (not found in any report)", "info")
        group = self.inputs.get("group")
        if group:
            inp.append({"name": "group", "label": "Risk-equation group", "value": dict((o["value"], o["label"]) for o in GROUP_OPTIONS)[group], "unit": "", "source": "entered by doctor"})
        else:
            ok = False; self._need(c, "group", "Risk-equation group (the guideline uses these two groups)", "choice", GROUP_OPTIONS)
        sbp = self.inputs.get("systolic_bp")
        if sbp is not None:
            inp.append({"name": "systolic_bp", "label": "Systolic blood pressure", "value": sbp, "unit": "mmHg", "source": "entered by doctor"})
        else:
            n_sbp, meta = self._bp_from_notes()
            if n_sbp is not None:
                sbp = n_sbp
                inp.append({"name": "systolic_bp", "label": "Systolic blood pressure", "value": sbp, "unit": "mmHg",
                            "source": meta["source"], "date": meta["date"], "record_id": meta["record_id"]})
            else:
                ok = False; self._need(c, "systolic_bp", "Systolic blood pressure (mmHg)", "number")
        treated, tsrc = self._bp_treated()
        inp.append({"name": "bp_treated", "label": "On blood-pressure medicine", "value": "yes" if treated else "no", "unit": "", "source": tsrc})
        smoker, ssrc = self.inputs.get("smoker"), "entered by doctor"
        if smoker is None and self.answers:
            smoker, ssrc = self.answers.smoking == "now", f"{self.ans_src}: {questionnaire.label('smoking', self.answers.smoking)}"
        if smoker is None:
            ok = False; self._need(c, "smoker", "Current smoker?", "yesno", hint="Not recorded anywhere in the patient's file.")
        else:
            inp.append({"name": "smoker", "label": "Current smoker", "value": "yes" if smoker else "no", "unit": "", "source": ssrc})
        diabetes, dsrc = self._diabetes()
        inp.append({"name": "diabetes", "label": "Diabetes", "value": "yes" if diabetes else "no", "unit": "", "source": dsrc})
        if self.on_statin:
            c["warnings"].append("The patient is on a statin. The equation assumes cholesterol measured without statin treatment, so the estimate may be low.")
        if not ok:
            return c
        try:
            r = scores.pce_10y_ascvd(age=self.age, sex=self.sex, group=group, total_cholesterol=tc, hdl=hdl, systolic_bp=sbp,
                                     bp_treated=treated, smoker=smoker, diabetes=diabetes)
        except NotApplicable as e:
            c["status"], c["warnings"] = "not_applicable", c["warnings"] + [str(e)]
            return c
        c["status"], c["result"] = "ok", {"value": r.value, "unit": "% over 10 years", "category": r.category}
        return c

    def egfr(self) -> dict:
        c = self._card("egfr", "Kidney function (eGFR)", "Estimated glomerular filtration rate from serum creatinine.",
                       "CKD-EPI 2021 creatinine equation (race-free)", "Inker LA et al., N Engl J Med 2021;385:1737-1749",
                       "Needs a steady-state creatinine. Less accurate with extreme muscle mass, acute illness or kidney injury; "
                       "it does not use urine albumin, so it is not a full CKD stage.")
        inp = c["inputs"]
        cr = self.inputs.get("creatinine_mg_dl")
        if cr is not None:
            inp.append({"name": "creatinine", "label": "Creatinine", "value": cr, "unit": "mg/dL", "source": "entered by doctor"})
        else:
            cr, desc = self._lab("creatinine")
            if desc:
                inp.append(desc)
            else:
                self._need(c, "creatinine_mg_dl", "Serum creatinine (mg/dL): none found in any report", "number")
        for ok_, name, val, label, unit, src in ((self.age is not None, "age", self.age, "Age", "years", "patient profile"),
                                                (self.sex is not None, "sex", self.sex, "Sex", "", self.sex_source)):
            if ok_:
                inp.append({"name": name, "label": label, "value": val, "unit": unit, "source": src})
        if self.age is None:
            self._need(c, "dob", "Date of birth is missing in the profile", "info")
        if self.sex is None:
            self._need(c, "sex", "Sex", "choice", [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}])
        if c["missing"]:
            return c
        try:
            r = scores.egfr_ckd_epi_2021(creatinine_mg_dl=cr, age=self.age, sex=self.sex)
        except NotApplicable as e:
            c["status"], c["warnings"] = "not_applicable", [str(e)]
            return c
        c["status"], c["result"] = "ok", {"value": r.value, "unit": "mL/min/1.73 m2", "category": r.category}
        return c

    def fib4(self) -> dict:
        c = self._card("fib4", "Liver fibrosis index (FIB-4)", "Non-invasive screening index for advanced liver fibrosis.",
                       "FIB-4 = (age x AST) / (platelets x sqrt(ALT))", "Sterling RK et al., Hepatology 2006;43:1317-1325; McPherson S et al., Am J Gastroenterol 2017;112:740-751",
                       "A screening index, not a diagnosis. Most useful in adults with risk factors for chronic liver disease; "
                       "less reliable under 35 years. Inputs should come from the same period.")
        inp = c["inputs"]
        vals = {}
        for key in ("ast", "alt", "platelets"):
            v, desc = self._lab(key)
            if desc:
                inp.append(desc); vals[key] = v
            else:
                self._need(c, key, f"{labs.TESTS[key][0]}: not found in any report", "info")
        if self.age is None:
            self._need(c, "dob", "Date of birth is missing in the profile", "info")
        else:
            inp.append({"name": "age", "label": "Age", "value": self.age, "unit": "years", "source": "patient profile"})
        if c["missing"]:
            return c
        dates = [self.latest[k].date for k in ("ast", "alt", "platelets") if self.latest[k].date]
        if dates and (max(dates) - min(dates)).days > 90:
            c["warnings"].append(f"The inputs come from reports {(max(dates) - min(dates)).days // 30} months apart; interpret with care.")
        try:
            r = scores.fib4(age=self.age, ast_u_l=vals["ast"], alt_u_l=vals["alt"], platelets_10e9_l=vals["platelets"])
        except NotApplicable as e:
            c["status"], c["warnings"] = "not_applicable", c["warnings"] + [str(e)]
            return c
        c["status"], c["result"] = "ok", {"value": r.value, "unit": "", "category": r.category}
        return c

    def anaemia(self) -> dict:
        c = self._card("anaemia", "Anaemia check (WHO thresholds)", "Haemoglobin compared with WHO thresholds for adults.",
                       "WHO haemoglobin thresholds, adults 15 years and over", "WHO. Haemoglobin concentrations for the diagnosis of anaemia and assessment of severity, 2011",
                       "Thresholds are for sea level and do not adjust for altitude or smoking. A low value is a finding, not a cause.")
        inp = c["inputs"]
        hb, desc = self._lab("hemoglobin")
        if desc:
            inp.append(desc)
        else:
            self._need(c, "hemoglobin", "Haemoglobin: not found in any report", "info")
        if self.age is None:
            self._need(c, "dob", "Date of birth is missing in the profile", "info")
        else:
            inp.append({"name": "age", "label": "Age", "value": self.age, "unit": "years", "source": "patient profile"})
        if self.sex is None:
            self._need(c, "sex", "Sex", "choice", [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}])
        else:
            inp.append({"name": "sex", "label": "Sex", "value": self.sex, "unit": "", "source": self.sex_source})
        pregnant = bool(self.inputs.get("pregnant"))
        psrc = "entered by doctor" if self.inputs.get("pregnant") is not None else "assumed no (not recorded)"
        if self.inputs.get("pregnant") is None and self.answers and self.answers.pregnant in ("yes", "no"):
            pregnant, psrc = self.answers.pregnant == "yes", self.ans_src
        if self.sex == "female":
            inp.append({"name": "pregnant", "label": "Pregnant", "value": "yes" if pregnant else "no", "unit": "", "source": psrc})
        if c["missing"]:
            return c
        try:
            r = scores.who_anaemia(hemoglobin_g_dl=hb, age=self.age, sex=self.sex, pregnant=pregnant)
        except NotApplicable as e:
            c["status"], c["warnings"] = "not_applicable", [str(e)]
            return c
        c["status"], c["result"] = "ok", {"value": r.value, "unit": "g/dL", "category": r.category}
        return c

    def glycaemia(self) -> dict:
        c = self._card("glycaemia", "Blood sugar status (ADA criteria)", "Where the latest HbA1c and fasting glucose fall against ADA diagnostic ranges.",
                       "ADA Standards of Care diagnostic criteria", "American Diabetes Association, Standards of Care in Diabetes, Diagnosis section",
                       "Only reports the range. A diagnosis needs confirmation (repeat testing, or symptoms with a random glucose of 200 mg/dL or more).")
        a1c, d1 = self._lab("hba1c")
        fpg, d2 = self._lab("fasting_glucose")
        c["inputs"] = [d for d in (d1, d2) if d]
        if not c["inputs"]:
            self._need(c, "hba1c", "HbA1c or fasting glucose: none found in any report", "info")
            return c
        results = scores.glycaemic_status(hba1c_percent=a1c, fasting_glucose_mg_dl=fpg)
        c["status"] = "ok"
        c["result"] = {"value": None, "unit": "", "category": "; ".join(f"{r.detail.split(',')[0]} {r.value:g}: {r.category}" for r in results)}
        return c

    def cad_model(self) -> dict:
        """SKM-1: trained cardiac model. The 'clinic' variant needs no exercise test; all six exercise/scan inputs switch to 'full'."""
        mc = heart_model.card()
        c = self._card(
            "cad_cleveland", "Coronary artery disease probability",
            "Estimated probability of more than 50% narrowing of a major coronary artery on angiography.",
            f"Risk calculation from the inputs above, based on {mc['data']['population']}",
            "Detrano R et al., Am J Cardiol 1989;64:304-310 (the patient data the calculation is based on)",
            " ".join(mc["limits"]))
        lo, hi = heart_model.AGE_RANGE
        if self.age is not None and not lo <= self.age <= hi:
            c["status"] = "not_applicable"
            c["warnings"].append(f"The patient is {self.age}; this calculation only covers ages {lo}-{hi}.")
            return c
        inp, vals, ok = c["inputs"], {}, True
        if self.age is None:
            ok = False; self._need(c, "dob", "Date of birth is missing in the profile", "info")
        else:
            vals["age"] = self.age; inp.append({"name": "age", "label": "Age", "value": self.age, "unit": "years", "source": "patient profile"})
        if self.sex is None:
            ok = False; self._need(c, "sex", "Sex", "choice", [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}])
        else:
            vals["sex"] = 1 if self.sex == "male" else 0
            inp.append({"name": "sex", "label": "Sex", "value": self.sex, "unit": "", "source": self.sex_source})
        tc, desc = self._lab("total_cholesterol")
        if desc:
            vals["chol"] = tc; inp.append(desc)
        else:
            ok = False; self._need(c, "total_cholesterol", "Total cholesterol (not found in any report)", "info")
        sbp = self.inputs.get("systolic_bp")
        src = "entered by doctor"
        if sbp is None:
            sbp, meta = self._bp_from_notes()
            src = meta["source"] if meta else src
        if sbp is None:
            ok = False; self._need(c, "systolic_bp", "Systolic blood pressure (mmHg)", "number")
        else:
            vals["trestbps"] = sbp; inp.append({"name": "systolic_bp", "label": "Resting systolic BP", "value": sbp, "unit": "mmHg", "source": src})
        fbs = self.inputs.get("fasting_sugar_over_120")
        if fbs is None:
            g, gdesc = self._lab("fasting_glucose")
            if gdesc:
                fbs = g > 120
                inp.append({**gdesc, "name": "fbs", "label": "Fasting glucose (above 120 mg/dL?)", "value": f"{g:g} ({'yes' if fbs else 'no'})", "unit": ""})
            else:
                ok = False; self._need(c, "fasting_sugar_over_120", "Fasting blood sugar above 120 mg/dL?", "yesno")
        else:
            inp.append({"name": "fbs", "label": "Fasting sugar above 120 mg/dL", "value": "yes" if fbs else "no", "unit": "", "source": "entered by doctor"})
        if fbs is not None:
            vals["fbs"] = 1 if fbs else 0
        derived_cp = None
        if self.inputs.get("chest_pain_type") is None and self.answers and questionnaire.is_recent_for_chest_pain(self.answers):
            t, why = questionnaire.chest_pain_type(self.answers)
            if t is not None:
                derived_cp = (t, f"worked out from the patient's booking answers ({why}); check with the patient")
        for key, inkey, label, opts in (
            ("cp", "chest_pain_type", "Chest-pain type", CP_OPTIONS), ("restecg", "resting_ecg", "Resting ECG", ECG_OPTIONS)):
            v = self.inputs.get(inkey)
            if v is None and inkey == "chest_pain_type" and derived_cp:
                vals[key] = derived_cp[0]
                inp.append({"name": inkey, "label": label, "value": dict((o["value"], o["label"]) for o in opts)[derived_cp[0]],
                            "unit": "", "source": derived_cp[1]})
                continue
            if v is None:
                ok = False; self._need(c, inkey, label, "choice", opts)
            else:
                vals[key] = v
                inp.append({"name": inkey, "label": label, "value": dict((o["value"], o["label"]) for o in opts)[v], "unit": "", "source": "entered by doctor"})
        ex = {k: self.inputs.get(k) for k in EXERCISE_INPUTS}
        given = {k: v for k, v in ex.items() if v is not None}
        variant = "full" if len(given) == len(EXERCISE_INPUTS) else "clinic"
        if given and variant == "clinic":
            c["warnings"].append(f"Exercise-test and scan results are used only when all six are given ({len(given)} of 6 entered); "
                                 "using the clinic-visit details only.")
        if variant == "full":
            for k, model_key in EXERCISE_INPUTS.items():
                v = ex[k]
                vals[model_key] = (1 if v else 0) if isinstance(v, bool) else v
                inp.append({"name": k, "label": heart_model.LABELS[model_key], "value": v if not isinstance(v, bool) else ("yes" if v else "no"),
                            "unit": "", "source": "entered by doctor"})
        if not ok:
            return c
        prob, drivers = heart_model.predict(variant, vals)
        m = mc["variants"][variant]
        c["status"] = "ok"
        c["result"] = {"value": round(prob * 100, 1), "unit": "% probability",
                       "category": "From clinic-visit details" if variant == "clinic" else "Includes exercise-test and scan results"}
        c["drivers"] = [d for d in drivers[:4]]
        c["model"] = {"variant": variant, "auroc": m["auroc"], "accuracy": m["accuracy"], "population": mc["data"]["population"]}
        return c

    # -- other sections ----------------------------------------------------------------------------
    def findings(self) -> list[dict]:
        trends = {t["key"]: t for t in labs.build_trends(self.values)}
        out = []
        for key, v in self.latest.items():
            if v.flag:
                d = v.as_dict()
                t = trends.get(key)
                d["trend"] = {"direction": t["direction"], "change": t["change"], "n": t["n"]} if t else None
                out.append(d)
        unkeyed = [v for v in self.values if v.key is None and v.flag]
        out += [v.as_dict() | {"trend": None} for v in unkeyed]
        return sorted(out, key=lambda x: x["date"] or "", reverse=True)

    def run(self) -> dict:
        today = self.today
        proposed = self.inputs.get("proposed_medications") or []
        return {
            "patient": {"id": self.patient.id, "age": self.age, "sex": self.sex},
            "answers": questionnaire.serialize(self.answers) if self.answers else None,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "findings": self.findings(),
            "trends": labs.build_trends(self.values),
            "panels": labs.panel_overview(self.values, today),
            "scores": [self.ascvd(), self.cad_model(), self.egfr(), self.fib4(), self.anaemia(), self.glycaemia()],
            "medication_safety": medsafety.check(self.current_meds, proposed),
            "follow_up": [{"date": c.consultation_date.isoformat(), "reason": c.reason, "follow_up": c.follow_up}
                          for c in self.consultations[:3] if c.follow_up and c.follow_up.strip().lower() not in ("none", "—", "-")],
            "diagnoses": [{"condition": d.condition, "status": d.status, "date": d.diagnosis_date.isoformat()} for d in self.diagnoses[:10]],
            "data_used": {"documents": len(self.documents), "values_read": len(self.values), "unread_documents": self.unread_documents},
            "disclaimer": ("Decision support, not a diagnosis or treatment recommendation. Values were read from report text by software and "
                           "must be checked against the original documents. Scores are published formulas with the limits shown on each card."),
        }


def analyze(db: Session, ctx: AuthorizedPatientContext, inputs: dict) -> dict:
    return Analysis(db, ctx, inputs).run()
