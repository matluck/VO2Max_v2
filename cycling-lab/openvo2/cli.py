# SPDX-License-Identifier: GPL-3.0-or-later
import argparse
import csv
from dataclasses import asdict
from pathlib import Path
from .core import Config, Interval, InvalidData, rolling
from .sim import demo

INPUT_HEADERS=["start_s","end_s","expired_l_stpd","feo2_dry","feco2_dry","status","representative"]
OUTPUT_HEADERS=["start_s","end_s","mode","status","reason","ve_l_min_stpd","vi_l_min_stpd",
                "feo2_dry","feco2_dry","vo2_l_min_stpd","vo2_ml_kg_min","vco2_l_min_stpd",
                "rer_measured","assumed_rer","legacy_unweighted_vo2_l_min"]

def write_csv(path,headers,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=headers)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if v is None else v) for k,v in row.items()})

def read_csv(path):
    intervals=[]
    with path.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or set(INPUT_HEADERS)-set(reader.fieldnames):
            raise InvalidData("missing required CSV columns: "+", ".join(INPUT_HEADERS))
        for lineno,r in enumerate(reader,2):
            try:
                status=r["status"]
                representative=r["representative"].lower()
                if representative not in ("true","false","1","0"):
                    raise InvalidData("representative must be true/false")
                intervals.append(Interval(float(r["start_s"]),float(r["end_s"]),
                   float(r["expired_l_stpd"]) if r["expired_l_stpd"].strip() else float("nan"),
                   float(r["feo2_dry"]) if r["feo2_dry"].strip() else float("nan"),
                   float(r["feco2_dry"]) if r["feco2_dry"].strip() else None,
                   status,representative in ("true","1")))
            except (TypeError,ValueError,AttributeError) as exc:
                raise InvalidData(f"CSV line {lineno}: {exc}") from exc
    if not intervals:
        raise InvalidData("CSV has no intervals")
    return intervals

def result_rows(intervals,cfg,window):
    rows=[]
    for a,b,r,reason in rolling(intervals,cfg,window):
        base=dict(start_s=a,end_s=b,mode=cfg.mode,status="model_ok" if r else "invalid",reason=reason)
        if r:
            base.update(asdict(r))
        rows.append(base)
    if not rows:
        raise InvalidData("no complete analysis window")
    return rows

def show(rows):
    valid=[r for r in rows if r["status"]=="model_ok"]
    print(f"Windows: {len(rows)}, valid model inputs: {len(valid)}, rejected: {len(rows)-len(valid)}")
    if valid:
        peak=max(valid,key=lambda r:r["vo2_ml_kg_min"])
        print(f"Highest modeled window: {peak['vo2_ml_kg_min']:.2f} ml/kg/min "
              f"({peak['vo2_l_min_stpd']:.3f} L/min STPD, {peak['start_s']:g}-{peak['end_s']:g} s)")
    else:
        print("No modeled peak (all windows invalid).")

def main(argv=None):
    p=argparse.ArgumentParser(description="OpenVO2 v0.1: OFFLINE model verification. NOT FOR HUMAN TESTING.")
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("demo",help="generate synthetic data and model comparison")
    d.add_argument("--out",type=Path,default=Path("demo-output"))
    a=sub.add_parser("analyze",help="analyze already-normalized interval CSV (offline)")
    a.add_argument("input",type=Path);a.add_argument("output",type=Path)
    a.add_argument("--mode",choices=["o2_only","haldane"],required=True)
    a.add_argument("--kg",type=float,required=True)
    a.add_argument("--rer",type=float,default=1.0,help="assumed RER for oxygen-only model")
    a.add_argument("--window",type=float,default=60.0)
    a.add_argument("--fio2",type=float,default=0.2093)
    a.add_argument("--fico2",type=float,default=0.0004)
    args=p.parse_args(argv)
    print("OFFLINE RESEARCH MODEL - not validated for human use or clinical decisions")
    try:
        if args.command=="demo":
            args.out.mkdir(parents=True,exist_ok=True)
            data,truth=demo()
            write_csv(args.out/"synthetic_intervals.csv",INPUT_HEADERS,[asdict(x) for x in data])
            heads=["start_s","end_s","stage","synthetic_power_w","true_vo2_l_min_stpd","true_rer","status"]
            write_csv(args.out/"synthetic_truth.csv",heads,[dict(zip(heads,t)) for t in truth])
            for mode in ("o2_only","haldane"):
                rows=result_rows(data,Config(75,mode=mode),60)
                write_csv(args.out/(mode+"_windows.csv"),OUTPUT_HEADERS,rows)
                print("\n"+mode+":");show(rows)
            print("\nSynthetic demo CSVs written to "+str(args.out.resolve()))
        else:
            if args.input.resolve() == args.output.resolve():
                raise InvalidData("output must differ from input")
            data=read_csv(args.input)
            cfg=Config(args.kg,args.fio2,args.fico2,args.mode,args.rer)
            rows=result_rows(data,cfg,args.window)
            write_csv(args.output,OUTPUT_HEADERS,rows)
            show(rows)
    except (InvalidData,OSError) as exc:
        p.exit(2,"Error: "+str(exc)+"\n")

if __name__=="__main__":
    main()
