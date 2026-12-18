# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline, non-human flow-fixture calibration research. Not a respiratory device."""
import argparse
import bisect
import csv
import hashlib
import io
import json
import math
import statistics
import sys
from pathlib import Path

FIELDS = ["data_kind", "fixture_id", "reference_id", "condition_id",
          "run_id", "level_id", "dp_pa", "reference_lps"]
IDENTITY = FIELDS[:4]
NOTICE = "NON-HUMAN BENCH ONLY; not physiological flow, volume, or VO2."
PRESSURE_GUARD = 495.0  # reject SDP810-500Pa range edge; not a safety threshold

def require(test, message):
    if not test:
        raise ValueError(message)

def number(value):
    v = float(value)
    require(math.isfinite(v), "non-finite value")
    return v

def read_csv(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 16_000_000, "CSV too large for this bench tool")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    require(reader.fieldnames == FIELDS, "CSV header must be: " + ",".join(FIELDS))
    rows = []
    for line, row in enumerate(reader, 2):
        try:
            require(set(row) == set(FIELDS) and all(v is not None and v.strip() for v in row.values()),
                    "missing or extra field")
            require(row["data_kind"] in ("synthetic", "bench"), "invalid data_kind")
            for key in FIELDS[:6]:
                require(row[key] == row[key].strip() and len(row[key]) <= 128,
                        "invalid identifier")
            row["dp_pa"] = number(row["dp_pa"])
            row["reference_lps"] = number(row["reference_lps"])
            require(abs(row["dp_pa"]) < PRESSURE_GUARD, "pressure near/outside sensor range")
            require(abs(row["reference_lps"]) <= 100, "reference units/scale suspect")
            rows.append(row)
        except (ValueError, TypeError) as e:
            raise ValueError(f"{path}: line {line}: {e}") from e
    require(bool(rows), "empty CSV")
    ident = {key: rows[0][key] for key in IDENTITY}
    require(all(all(row[k] == v for k, v in ident.items()) for row in rows),
            "mixed fixture/reference/condition/data_kind")
    return rows, ident, hashlib.sha256(raw).hexdigest()

def fit(path):
    rows, ident, digest = read_csv(path)
    groups = {}
    for row in rows:
        groups.setdefault(row["level_id"], []).append(row)
    require("zero" in groups, "explicit zero level required")
    require(len(groups["zero"]) >= 3, "at least three zero observations required")
    knots = []
    diagnostics = []
    for label, obs in groups.items():
        require(len(obs) >= 3, f"{label}: at least three observations required")
        dps = [r["dp_pa"] for r in obs]
        flows = [r["reference_lps"] for r in obs]
        if label == "zero":
            require(all(q == 0 for q in flows), "zero level reference must be exactly zero")
        else:
            require(all(q > 0 for q in flows) or all(q < 0 for q in flows),
                    f"{label}: mixed or zero reference direction")
        p, q = statistics.median(dps), statistics.median(flows)
        knots.append((p, q))
        diagnostics.append({"level_id":label,"n":len(obs),"median_dp_pa":p,
                            "median_reference_lps":q,"dp_span_pa":max(dps)-min(dps),
                            "reference_span_lps":max(flows)-min(flows)})
    knots.sort()
    require(sum(q < 0 for _,q in knots) >= 3 and sum(q > 0 for _,q in knots) >= 3,
            "at least three levels each way required")
    require(all(p1 > p0 and q1 > q0 for (p0,q0),(p1,q1) in zip(knots,knots[1:])),
            "nonmonotonic/duplicate median levels; inspect fixture and sign convention")
    return {"schema":1,"notice":NOTICE,"identity":ident,"input_sha256":digest,
            "fit_run_ids":sorted({r["run_id"] for r in rows}),
            "knots":[{"dp_pa":p,"reference_lps":q} for p,q in knots],
            "diagnostics":diagnostics}

def load_model(path):
    m = json.loads(Path(path).read_text(encoding="utf-8"))
    require(isinstance(m, dict) and m.get("schema") == 1 and m.get("notice") == NOTICE,
            "unknown model schema/notice")
    ident = m.get("identity")
    require(isinstance(ident,dict) and set(ident) == set(IDENTITY) and
            ident["data_kind"] in ("synthetic","bench") and
            all(isinstance(v,str) and v for v in ident.values()), "invalid identity")
    runs = m.get("fit_run_ids")
    require(isinstance(runs,list) and runs and all(isinstance(x,str) and x for x in runs),
            "invalid fit run IDs")
    knots = m.get("knots")
    require(isinstance(knots,list) and len(knots) >= 7, "invalid knots")
    require(all(isinstance(x,dict) and set(x)=={"dp_pa","reference_lps"} for x in knots),
            "invalid knot fields")
    pq = [(number(x["dp_pa"]),number(x["reference_lps"])) for x in knots]
    require(all(abs(p)<PRESSURE_GUARD and abs(q)<=100 for p,q in pq)
            and all(b[0]>a[0] and b[1]>a[1] for a,b in zip(pq,pq[1:]))
            and sum(q==0 for p,q in pq)==1
            and sum(q<0 for p,q in pq)>=3 and sum(q>0 for p,q in pq)>=3,
            "invalid model knot order/range")
    return m, pq

def interpolate(knots, pressure):
    if not math.isfinite(pressure) or pressure < knots[0][0] or pressure > knots[-1][0]:
        return None  # never clamp or extrapolate
    p = [x[0] for x in knots]
    j = bisect.bisect_left(p, pressure)
    if p[j] == pressure:
        return knots[j][1]
    a,b = knots[j-1],knots[j]
    return a[1] + (pressure-a[0])/(b[0]-a[0])*(b[1]-a[1])

def metrics(errors):
    if not errors:
        return {"n":0,"bias_lps":None,"mae_lps":None,"rmse_lps":None,"max_abs_lps":None}
    return {"n":len(errors),"bias_lps":statistics.mean(errors),
            "mae_lps":statistics.mean(abs(e) for e in errors),
            "rmse_lps":math.sqrt(statistics.mean(e*e for e in errors)),
            "max_abs_lps":max(abs(e) for e in errors)}

def verify(model_path, path):
    m, knots = load_model(model_path)
    rows, ident, digest = read_csv(path)
    require(ident == m["identity"], "fixture/reference/condition/data_kind mismatch")
    require(not set(m["fit_run_ids"]) & {r["run_id"] for r in rows},
            "verification runs overlap fit runs")
    by = {k:[] for k in ("negative","zero","positive")}
    excluded = {k:0 for k in by}
    for r in rows:
        q = r["reference_lps"]
        direction = "negative" if q<0 else "positive" if q>0 else "zero"
        y = interpolate(knots,r["dp_pa"])
        if y is None:
            excluded[direction] += 1
        else:
            by[direction].append(y-q)
    require(all(by[k] or excluded[k] for k in by),
            "verification dataset must include both directions and zero")
    report={"schema":1,"notice":NOTICE,"identity":ident,"input_sha256":digest,
            "model_sha256":hashlib.sha256(Path(model_path).read_bytes()).hexdigest(),
            "verify_run_ids":sorted({r["run_id"] for r in rows}),
            "total_rows":len(rows),"excluded_outside_fit_pressure_by_direction":excluded,
            "metrics_by_direction":{k:metrics(v) for k,v in by.items()},
            "all_in_range_metrics":metrics([e for values in by.values() for e in values]),
            "interpretation":"Numerical holdout results only. No pass/fail safety or accuracy certification."}
    return report

def write_json(path, data):
    with open(path,"x",encoding="utf-8",newline="\n") as f:
        json.dump(data,f,indent=2,allow_nan=False)
        f.write("\n")

def demo(folder):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    for name, levels, run in [("synthetic-fit.csv",[-3,-2,-1,0,1,2,3],"fit-demo"),
                              ("synthetic-verify.csv",[-2.5,-1.5,-.5,0,.5,1.5,2.5],"verify-demo")]:
        with open(folder/name,"x",encoding="utf-8",newline="") as f:
            w=csv.writer(f)
            w.writerow(FIELDS)
            for i,q in enumerate(levels):
                for noise in (-.03,0,.03):
                    # Fictional relation, NOT a real sensor calibration.
                    p=1.5+12*q+2*q*abs(q)+noise
                    w.writerow(["synthetic","fictional-head","fictional-ref","fictional-air",
                                run,"zero" if q==0 else f"L{i}",f"{p:.6f}",str(q)])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    a=sub.add_parser("demo");a.add_argument("folder")
    a=sub.add_parser("fit");a.add_argument("csv");a.add_argument("model_json")
    a=sub.add_parser("verify");a.add_argument("model_json");a.add_argument("csv");a.add_argument("report_json")
    args=parser.parse_args()
    try:
        if args.command=="demo":
            demo(args.folder)
        elif args.command=="fit":
            write_json(args.model_json,fit(args.csv))
        else:
            write_json(args.report_json,verify(args.model_json,args.csv))
        print(NOTICE)
        return 0
    except (OSError,ValueError,TypeError,KeyError,OverflowError,csv.Error) as e:
        print(f"Error: {e}",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
