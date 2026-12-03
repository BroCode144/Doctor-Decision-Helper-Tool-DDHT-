"""Whole-pipeline screening metrics on the synthetic patients in the final black-box CSV.

Truth = each patient's hidden condition (from datasets/synthetic_india). Prediction = whether the app's answer raises
the matching flag. Synthetic labels: report every number as "on synthetic data".

    python3 pipeline_metrics.py DDHT_decision_support_blackbox_FINAL.csv pipeline_classification_metrics.csv
"""
import csv, math, re, sys
rows=[r for r in csv.DictReader(open(sys.argv[1],encoding="utf-8-sig")) if r["Source"]=="synthetic_india"]
COND="Hidden true condition (not sent to app)"
def parse(r):
    seg=r["Actual output"].split(" / ")
    names=[e.split(",")[0].replace("card=","").strip() for e in r["Expected output"].split("; ")]
    out={}
    for n,s in zip(names,seg):
        p=[x.strip() for x in s.split(" | ")]
        st=p[0]; val=None; cat=""
        if st=="ok":
            if n=="glycaemia":
                m=re.search(r"HbA1c ([\d.]+): (\w+)",p[1]); val=float(m.group(1)); cat=m.group(2)
            else:
                val=float(p[1]); cat=p[2]
        out[n]=(st,val,cat)
    return out
LIVER={"acute_viral_hepatitis","alcoholic_liver_disease","fatty_liver_nafld"}
data=[]
for r in rows:
    o=parse(r); c=r[COND]; known_dm="diabetes=True" in r["Input"]
    eg=o["egfr"]; an=o["anaemia"]; fb=o["fib4"]; gl=o["glycaemia"]; asc=o["ascvd_10y"]
    flags={
     "Kidney (eGFR < 60)": (eg[1] is not None and eg[1]<60, c=="chronic_kidney_disease", eg[1] and -eg[1]),
     "Anaemia (WHO, any)": ("no anaemia" not in an[2], c=="iron_deficiency_anaemia", an[1] and -an[1]),
     "Liver (FIB-4 not low)": (fb[2] and not fb[2].startswith("low"), c in LIVER, fb[1]),
     "Diabetes (HbA1c >= 6.5)": (gl[2]=="diabetes", c=="type2_diabetes_new" or known_dm, gl[1] if gl[0]=="ok" else None),
     "Heart (ASCVD >= 7.5%)": (asc[0]=="ok" and asc[1]>=7.5, c=="acute_coronary_syndrome", asc[1] if asc[0]=="ok" else None),
    }
    pred_any=any(v[0] for v in flags.values()); true_any=any(v[1] for v in flags.values())
    flags["WHOLE PIPELINE (any flag vs any covered condition)"]=(pred_any,true_any,None)
    data.append(flags)
def wilson(k,n):
    if n==0: return (float("nan"),)*2
    z=1.96;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return c-h,c+h
def auroc(pairs):
    pos=[s for s,y in pairs if y];neg=[s for s,y in pairs if not y]
    if not pos or not neg: return None
    w=sum(1 if a>b else .5 if a==b else 0 for a in pos for b in neg); return w/(len(pos)*len(neg))
res=[]
for k in data[0]:
    tp=sum(d[k][0] and d[k][1] for d in data); fp=sum(d[k][0] and not d[k][1] for d in data)
    fn=sum(not d[k][0] and d[k][1] for d in data); tn=sum(not d[k][0] and not d[k][1] for d in data)
    n=tp+fp+fn+tn; f=lambda a,b: a/b if b else float("nan")
    sens=f(tp,tp+fn); spec=f(tn,tn+fp); prec=f(tp,tp+fp); npv=f(tn,tn+fn); acc=f(tp+tn,n)
    f1=f(2*tp,2*tp+fp+fn); bal=(sens+spec)/2
    mccd=math.sqrt((tp+fp)*(tp+fn)*(tn+fp)*(tn+fn)); mcc=(tp*tn-fp*fn)/mccd if mccd else float("nan")
    au=auroc([(d[k][2],d[k][1]) for d in data if d[k][2] is not None])
    lo,hi=wilson(tp,tp+fn)
    res.append(dict(Check=k,N=n,TP=tp,FP=fp,FN=fn,TN=tn,Accuracy=acc,Sensitivity_Recall=sens,Sens_95CI=f"{lo:.2f}-{hi:.2f}",
        Specificity=spec,Precision_PPV=prec,NPV=npv,F1=f1,Balanced_accuracy=bal,MCC=mcc,AUROC="" if au is None else au))
fmt=lambda v: f"{v:.2f}" if isinstance(v,float) else v
with open(sys.argv[2],"w",newline="",encoding="utf-8-sig") as fh:
    w=csv.DictWriter(fh,fieldnames=list(res[0]));w.writeheader();[w.writerow({k:fmt(v) for k,v in r.items()}) for r in res]
for r in res: print(" | ".join(f"{k}={fmt(v)}" for k,v in r.items()))
