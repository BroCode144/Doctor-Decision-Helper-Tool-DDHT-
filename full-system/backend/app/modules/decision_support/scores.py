"""Published clinical formulas used by the decision-support module.

Pure functions: no database, no network, no LLM. Every constant is taken from the cited publication and is
checked against published worked examples in tests/test_decision_support.py.

Nothing here produces a diagnosis or a treatment recommendation. Each function returns a number (and, where the
source publication defines them, its standard category) so a doctor can see exactly how it was obtained.
"""

import math
from dataclasses import dataclass


class NotApplicable(ValueError):
    """Inputs are outside the range the published equation was built and validated for."""


# ---------------------------------------------------------------------------
# 1. 10-year ASCVD risk: 2013 ACC/AHA Pooled Cohort Equations
#    Goff DC Jr et al. Circulation 2014;129(25 Suppl 2):S49-73.
#    Coefficient table: Appendix 7 of the 2013 ACC/AHA risk-assessment guideline.
# ---------------------------------------------------------------------------
_PCE_TERMS = ("ln_age", "ln_age_sq", "ln_tc", "ln_age_ln_tc", "ln_hdl", "ln_age_ln_hdl", "ln_trt_sbp",
              "ln_age_ln_trt_sbp", "ln_untrt_sbp", "ln_age_ln_untrt_sbp", "smoker", "ln_age_smoker", "diabetes")
# (sex, group) -> (coefficients in the order of _PCE_TERMS, population mean of the sum, baseline 10-year survival)
_PCE = {
    ("female", "white"): ((-29.799, 4.884, 13.540, -3.114, -13.578, 3.149, 2.019, 0, 1.957, 0, 7.574, -1.665, 0.661), -29.18, 0.9665),
    ("female", "aa"): ((17.114, 0, 0.940, 0, -18.920, 4.475, 29.291, -6.432, 27.820, -6.087, 0.691, 0, 0.874), 86.61, 0.9533),
    ("male", "white"): ((12.344, 0, 11.853, -2.664, -7.990, 1.769, 1.797, 0, 1.764, 0, 7.837, -1.795, 0.658), 61.18, 0.9144),
    ("male", "aa"): ((2.469, 0, 0.302, 0, -0.307, 0, 1.916, 0, 1.809, 0, 0.549, 0, 0.645), 19.54, 0.8954),
}
PCE_RANGES = {"age": (40, 79), "total_cholesterol": (130, 320), "hdl": (20, 100), "systolic_bp": (90, 200)}


@dataclass(frozen=True)
class ScoreResult:
    value: float
    category: str
    detail: str


def pce_10y_ascvd(*, age: float, sex: str, group: str, total_cholesterol: float, hdl: float, systolic_bp: float,
                  bp_treated: bool, smoker: bool, diabetes: bool) -> ScoreResult:
    """Estimated probability (%) of a first hard ASCVD event within 10 years.

    `group` is "white" (also used for patients who are neither White nor African American, as the guideline
    advises) or "aa" (African American). Valid for ages 40-79, TC 130-320 mg/dL, HDL 20-100 mg/dL, SBP 90-200 mmHg,
    in adults without known ASCVD and not on statins (the cohorts the equations were built on).
    """
    if sex not in ("male", "female") or group not in ("white", "aa"):
        raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
    for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
        lo, hi = PCE_RANGES[name]
        if not lo <= value <= hi:
            raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
    coefs, mean, s0 = _PCE[(sex, group)]
    la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
    ls = math.log(systolic_bp)
    sm, dm = 1.0 if smoker else 0.0, 1.0 if diabetes else 0.0
    x = {
        "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
        "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
        "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
    }
    total = sum(c * x[t] for c, t in zip(coefs, _PCE_TERMS))
    risk = 1.0 - s0 ** math.exp(total - mean)
    pct = round(risk * 100, 1)
    # 2013 ACC/AHA risk groups
    category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")


# ---------------------------------------------------------------------------
# 2. Kidney function: CKD-EPI 2021 creatinine equation (race-free)
#    Inker LA et al. N Engl J Med 2021;385:1737-49. Constants as published by the National Kidney Foundation.
# ---------------------------------------------------------------------------
_EGFR_STAGES = ((90, "G1 (90 or above): normal or high"), (60, "G2 (60-89): mildly decreased"),
                (45, "G3a (45-59): mildly to moderately decreased"), (30, "G3b (30-44): moderately to severely decreased"),
                (15, "G4 (15-29): severely decreased"), (-1, "G5 (below 15): kidney failure range"))


def egfr_ckd_epi_2021(*, creatinine_mg_dl: float, age: float, sex: str) -> ScoreResult:
    """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
    if sex not in ("male", "female"):
        raise NotApplicable("The equation needs the recorded sex (male or female).")
    if age < 18:
        raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
    if not 0.2 <= creatinine_mg_dl <= 20:
        raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
    kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
    r = creatinine_mg_dl / kappa
    egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
    val = round(egfr, 1)
    stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
    return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")


# ---------------------------------------------------------------------------
# 3. Liver fibrosis index: FIB-4
#    Sterling RK et al. Hepatology 2006;43:1317-25. Age-adjusted lower cut-off for 65+: McPherson S et al.
#    Am J Gastroenterol 2017;112:740-51.
# ---------------------------------------------------------------------------
def fib4(*, age: float, ast_u_l: float, alt_u_l: float, platelets_10e9_l: float) -> ScoreResult:
    """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
    if age < 18:
        raise NotApplicable("FIB-4 is for adults.")
    if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
        raise NotApplicable("AST, ALT and platelet count must be positive.")
    value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
    low = 2.0 if age >= 65 else 1.30
    if value < low:
        cat = f"low probability of advanced fibrosis (below {low:g})"
    elif value <= 2.67:
        cat = f"indeterminate ({low:g} to 2.67)"
    else:
        cat = "high probability of advanced fibrosis (above 2.67)"
    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))


# ---------------------------------------------------------------------------
# 4. Anaemia: WHO haemoglobin thresholds (2011), adults 15 years and over, at sea level
#    WHO. Haemoglobin concentrations for the diagnosis of anaemia and assessment of severity. WHO/NMH/NHD/MNM/11.1
# ---------------------------------------------------------------------------
def who_anaemia(*, hemoglobin_g_dl: float, age: float, sex: str, pregnant: bool = False) -> ScoreResult:
    if age < 15:
        raise NotApplicable("These thresholds are for people 15 years and over.")
    if sex not in ("male", "female"):
        raise NotApplicable("The thresholds depend on sex.")
    if not 3 <= hemoglobin_g_dl <= 25:
        raise NotApplicable("Haemoglobin is outside a plausible range (3-25 g/dL); check the value and unit.")
    cutoff = 13.0 if sex == "male" else 11.0 if pregnant else 12.0
    if hemoglobin_g_dl >= cutoff:
        return ScoreResult(hemoglobin_g_dl, "no anaemia by WHO threshold", f"Haemoglobin at or above {cutoff:g} g/dL")
    mild_floor = 11.0
    sev = "mild" if hemoglobin_g_dl >= mild_floor else "moderate" if hemoglobin_g_dl >= 8.0 else "severe"
    if sex == "female" and pregnant:  # pregnancy: mild 10.0-10.9, moderate 7.0-9.9, severe <7.0
        sev = "mild" if hemoglobin_g_dl >= 10.0 else "moderate" if hemoglobin_g_dl >= 7.0 else "severe"
    return ScoreResult(hemoglobin_g_dl, f"{sev} anaemia by WHO threshold", f"Haemoglobin below {cutoff:g} g/dL")


# ---------------------------------------------------------------------------
# 5. Glycaemic status: ADA Standards of Care diagnostic criteria
#    American Diabetes Association. Standards of Care in Diabetes, Section 2 (Diagnosis).
# ---------------------------------------------------------------------------
def glycaemic_status(*, hba1c_percent: float | None = None, fasting_glucose_mg_dl: float | None = None) -> list[ScoreResult]:
    """Category for each available test. A diagnosis needs confirmation (two abnormal results, or one abnormal
    result with classic symptoms or a random glucose of 200 mg/dL or more); this only reports the range."""
    out = []
    if hba1c_percent is not None:
        v = hba1c_percent
        cat = "normal range (<5.7%)" if v < 5.7 else "prediabetes range (5.7%-6.4%)" if v < 6.5 else "diabetes range (6.5% or above)"
        out.append(ScoreResult(v, cat, "HbA1c, ADA criteria"))
    if fasting_glucose_mg_dl is not None:
        v = fasting_glucose_mg_dl
        cat = "normal range (<100 mg/dL)" if v < 100 else "prediabetes range (100-125 mg/dL)" if v < 126 else "diabetes range (126 mg/dL or above)"
        out.append(ScoreResult(v, cat, "Fasting plasma glucose, ADA criteria"))
    return out
