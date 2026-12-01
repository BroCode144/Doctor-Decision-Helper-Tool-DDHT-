"""Medication safety check: duplicate therapy and a SMALL curated list of well-established interactions.

Every entry cites the drug label or guideline it comes from. This is deliberately not a full interaction database:
a pair that is not listed is NOT being declared safe. The result says how many of the patient's medicines it could
and could not recognise. It never recommends starting, stopping or changing a medicine.
"""

import re
from dataclasses import dataclass

# ingredient -> classes it belongs to (only drugs this module knows about)
CLASSES: dict[str, set[str]] = {
    # anticoagulants / antiplatelets
    "warfarin": {"warfarin"}, "aspirin": {"aspirin", "antiplatelet"}, "clopidogrel": {"clopidogrel", "antiplatelet"},
    # NSAIDs
    "ibuprofen": {"nsaid"}, "naproxen": {"nsaid"}, "diclofenac": {"nsaid"}, "ketorolac": {"nsaid"},
    "indomethacin": {"nsaid"}, "celecoxib": {"nsaid"}, "etoricoxib": {"nsaid"}, "aceclofenac": {"nsaid"},
    # renin-angiotensin
    "lisinopril": {"acei"}, "enalapril": {"acei"}, "ramipril": {"acei"}, "captopril": {"acei"}, "perindopril": {"acei"},
    "losartan": {"arb"}, "telmisartan": {"arb"}, "valsartan": {"arb"}, "olmesartan": {"arb"}, "candesartan": {"arb"},
    "irbesartan": {"arb"},
    # potassium-raising
    "spironolactone": {"k_sparing"}, "eplerenone": {"k_sparing"}, "amiloride": {"k_sparing"}, "triamterene": {"k_sparing"},
    "potassium chloride": {"potassium_supplement"},
    # thiazides, loop
    "hydrochlorothiazide": {"thiazide"}, "chlorthalidone": {"thiazide"}, "indapamide": {"thiazide"},
    "furosemide": {"loop"},
    # statins
    "simvastatin": {"statin", "simvastatin"}, "atorvastatin": {"statin", "atorvastatin"}, "rosuvastatin": {"statin"},
    "pravastatin": {"statin"}, "lovastatin": {"statin", "lovastatin"}, "pitavastatin": {"statin"},
    # calcium channel blockers / rate control
    "amlodipine": {"amlodipine", "ccb"}, "nifedipine": {"ccb"}, "verapamil": {"verapamil", "ccb_rate"},
    "diltiazem": {"ccb_rate"},
    "metoprolol": {"beta_blocker"}, "atenolol": {"beta_blocker"}, "propranolol": {"beta_blocker"},
    "bisoprolol": {"beta_blocker"}, "carvedilol": {"beta_blocker"},
    "digoxin": {"digoxin"}, "amiodarone": {"amiodarone"},
    # nitrates and PDE5 inhibitors
    "isosorbide mononitrate": {"nitrate"}, "isosorbide dinitrate": {"nitrate"}, "nitroglycerin": {"nitrate"},
    "glyceryl trinitrate": {"nitrate"}, "sildenafil": {"pde5"}, "tadalafil": {"pde5"}, "vardenafil": {"pde5"},
    # antidepressants and serotonergic
    "fluoxetine": {"ssri"}, "sertraline": {"ssri"}, "paroxetine": {"ssri"}, "citalopram": {"ssri"},
    "escitalopram": {"ssri"}, "venlafaxine": {"snri"}, "duloxetine": {"snri"},
    "phenelzine": {"maoi"}, "tranylcypromine": {"maoi"}, "selegiline": {"maoi"}, "linezolid": {"maoi"},
    "tramadol": {"tramadol"},
    # anti-infectives
    "clarithromycin": {"strong_cyp3a4", "macrolide_cyp3a4", "atorva_limit"}, "erythromycin": {"strong_cyp3a4", "macrolide_cyp3a4"},
    "itraconazole": {"strong_cyp3a4", "azole", "atorva_limit"}, "ketoconazole": {"strong_cyp3a4", "azole"},
    "posaconazole": {"strong_cyp3a4", "azole"}, "fluconazole": {"azole"}, "voriconazole": {"azole"},
    "ritonavir": {"strong_cyp3a4"},
    "metronidazole": {"metronidazole"}, "co-trimoxazole": {"cotrimoxazole"}, "cotrimoxazole": {"cotrimoxazole"},
    "sulfamethoxazole": {"cotrimoxazole"}, "trimethoprim": {"cotrimoxazole"},
    # others
    "methotrexate": {"methotrexate"}, "lithium": {"lithium"},
    "omeprazole": {"ppi", "ppi_cyp2c19"}, "esomeprazole": {"ppi", "ppi_cyp2c19"}, "pantoprazole": {"ppi"},
    "lansoprazole": {"ppi"}, "rabeprazole": {"ppi"},
    "paracetamol": set(), "acetaminophen": set(), "oral rehydration salts": set(), "metformin": set(), "cetirizine": set(), "ambroxol": set(),
}
ALIASES = {"acetaminophen": "paracetamol", "cotrimoxazole": "co-trimoxazole", "glyceryl trinitrate": "nitroglycerin",
           "ors": "oral rehydration salts"}


@dataclass(frozen=True)
class Rule:
    a: str
    b: str
    severity: str   # "avoid" (contraindicated / avoid combination) or "caution"
    effect: str
    source: str


R = Rule
RULES = [
    R("warfarin", "nsaid", "caution", "Higher risk of serious bleeding.", "Warfarin (Coumadin) prescribing information"),
    R("warfarin", "aspirin", "caution", "Higher risk of serious bleeding.", "Warfarin (Coumadin) prescribing information"),
    R("warfarin", "azole", "caution", "Azole antifungals can raise INR and bleeding risk.", "Warfarin (Coumadin) prescribing information"),
    R("warfarin", "metronidazole", "caution", "Metronidazole can raise INR and bleeding risk.", "Warfarin (Coumadin) prescribing information"),
    R("warfarin", "cotrimoxazole", "caution", "Sulfamethoxazole/trimethoprim can raise INR and bleeding risk.", "Warfarin (Coumadin) prescribing information"),
    R("warfarin", "amiodarone", "caution", "Amiodarone can raise INR and bleeding risk.", "Warfarin (Coumadin) prescribing information"),
    R("acei", "k_sparing", "caution", "Risk of high potassium (hyperkalaemia).", "ACE-inhibitor prescribing information (e.g. lisinopril)"),
    R("acei", "potassium_supplement", "caution", "Risk of high potassium (hyperkalaemia).", "ACE-inhibitor prescribing information (e.g. lisinopril)"),
    R("arb", "k_sparing", "caution", "Risk of high potassium (hyperkalaemia).", "ARB prescribing information (e.g. losartan)"),
    R("arb", "potassium_supplement", "caution", "Risk of high potassium (hyperkalaemia).", "ARB prescribing information (e.g. losartan)"),
    R("acei", "arb", "caution", "Dual renin-angiotensin blockade: more hyperkalaemia, low blood pressure and kidney injury.", "ACE-inhibitor and ARB prescribing information; ONTARGET trial"),
    R("simvastatin", "amlodipine", "caution", "Simvastatin dose should not exceed 20 mg daily with amlodipine (myopathy risk).", "Simvastatin (Zocor) prescribing information"),
    R("simvastatin", "strong_cyp3a4", "avoid", "Contraindicated: much higher simvastatin levels, risk of myopathy and rhabdomyolysis.", "Simvastatin (Zocor) prescribing information"),
    R("atorvastatin", "atorva_limit", "caution", "Raises atorvastatin levels (myopathy risk); the label advises limiting the atorvastatin dose with clarithromycin or itraconazole.", "Atorvastatin (Lipitor) prescribing information"),
    R("lovastatin", "strong_cyp3a4", "avoid", "Contraindicated: much higher lovastatin levels, risk of myopathy and rhabdomyolysis.", "Lovastatin prescribing information"),
    R("pde5", "nitrate", "avoid", "Contraindicated: can cause severe, life-threatening low blood pressure.", "Sildenafil / tadalafil prescribing information"),
    R("methotrexate", "nsaid", "caution", "NSAIDs can raise methotrexate levels and toxicity.", "Methotrexate prescribing information"),
    R("ssri", "maoi", "avoid", "Contraindicated: risk of serotonin syndrome.", "SSRI prescribing information"),
    R("snri", "maoi", "avoid", "Contraindicated: risk of serotonin syndrome.", "SNRI prescribing information"),
    R("tramadol", "ssri", "caution", "Risk of serotonin syndrome and seizures.", "Tramadol prescribing information"),
    R("clopidogrel", "ppi_cyp2c19", "caution", "Omeprazole/esomeprazole reduce clopidogrel's antiplatelet effect; the label advises avoiding the combination.", "Clopidogrel (Plavix) prescribing information"),
    R("digoxin", "amiodarone", "caution", "Raises digoxin levels; toxicity risk.", "Digoxin prescribing information"),
    R("digoxin", "verapamil", "caution", "Raises digoxin levels; toxicity risk.", "Digoxin prescribing information"),
    R("lithium", "nsaid", "caution", "NSAIDs can raise lithium levels.", "Lithium prescribing information"),
    R("lithium", "acei", "caution", "ACE inhibitors can raise lithium levels.", "Lithium prescribing information"),
    R("lithium", "thiazide", "caution", "Thiazides can raise lithium levels.", "Lithium prescribing information"),
    R("beta_blocker", "ccb_rate", "caution", "Risk of slow heart rate and heart block.", "Verapamil / diltiazem prescribing information"),
]
DUPLICATE_CLASSES = {"statin": "statins", "nsaid": "NSAIDs", "acei": "ACE inhibitors", "arb": "ARBs", "ssri": "SSRIs", "ppi": "proton-pump inhibitors"}

_STOP = re.compile(r"\b(\d+(\.\d+)?\s*(mg|mcg|µg|g|ml|iu|units?|%)(/\d+(\.\d+)?\s*(ml|mg))?|tablets?|tabs?|capsules?|caps?|syrup|injection|"
                   r"continued|sr|er|xl|cr|od|bd|tds|once|daily|twice)\b", re.I)


def ingredient(name: str) -> str | None:
    """Best-effort: the known ingredient named in a free-text medication entry, or None."""
    n = _STOP.sub(" ", name.lower())
    n = re.sub(r"[^a-z\- ]", " ", n)
    n = re.sub(r"\s+", " ", n).strip()
    for known in sorted(CLASSES, key=len, reverse=True):
        if re.search(rf"\b{re.escape(known)}\b", n):
            return ALIASES.get(known, known)
    return None


def check(current: list[str], proposed: list[str] | None = None) -> dict:
    """`current`: medication names the patient is taking now. `proposed`: optional new medicines to check against them."""
    proposed = proposed or []
    items = [(name, "current") for name in current] + [(name, "proposed") for name in proposed]
    recognised: list[tuple[str, str, str]] = []  # (display name, ingredient, status)
    unrecognised = []
    for name, status in items:
        ing = ingredient(name)
        if ing is None:
            unrecognised.append(name.strip())
        else:
            recognised.append((name.strip(), ing, status))

    interactions, seen = [], set()
    for i, (n1, i1, s1) in enumerate(recognised):
        for n2, i2, s2 in recognised[i + 1:]:
            if i1 == i2:
                continue
            c1, c2 = CLASSES.get(i1, set()) | {i1}, CLASSES.get(i2, set()) | {i2}
            for rule in RULES:
                if (rule.a in c1 and rule.b in c2) or (rule.a in c2 and rule.b in c1):
                    key = (frozenset((n1, n2)), rule.effect)
                    if key in seen:
                        continue
                    seen.add(key)
                    interactions.append({"drugs": [n1, n2], "severity": rule.severity, "effect": rule.effect,
                                         "source": rule.source, "involves_proposed": "proposed" in (s1, s2)})
    duplicates = []
    by_ing: dict[str, list[str]] = {}
    for n, ing, _ in recognised:
        by_ing.setdefault(ing, []).append(n)
    for ing, names in by_ing.items():
        if len(names) > 1:
            duplicates.append({"kind": "same medicine", "drugs": names,
                               "note": f"{ing.title()} appears more than once. This may be a continued prescription rather than a true duplicate."})
    for cls, label in DUPLICATE_CLASSES.items():
        members = sorted({ing for _, ing, _ in recognised if cls in CLASSES.get(ing, set())})
        if len(members) > 1:
            duplicates.append({"kind": "same class", "drugs": members, "note": f"More than one of the {label} class."})
    interactions.sort(key=lambda x: (x["severity"] != "avoid", not x["involves_proposed"]))
    return {
        "checked_medicines": [{"name": n, "ingredient": ing, "status": s} for n, ing, s in recognised],
        "not_recognised": unrecognised,
        "interactions": interactions,
        "duplicates": duplicates,
        "rules_in_database": len(RULES),
        "note": ("Checked against a short curated list of well-established interactions taken from drug labels. A pair that is "
                 "not listed is not necessarily safe, and allergies and kidney or liver dosing are not covered. Use your "
                 "formulary's full interaction checker before prescribing."),
    }
