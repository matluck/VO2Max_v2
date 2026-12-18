# SPDX-License-Identifier: GPL-3.0-or-later
"""Inspect DECLARED bench software profiles. Never identify sensors or approve use."""
import argparse
import collections
import json
from pathlib import Path
import sys
from capture import check_record, reject_constant, UINT

REGISTRY = Path(__file__).resolve().parents[1] / "profiles.json"
NOTICE = "NON-HUMAN BENCH ONLY; transport observations, not hardware identity, accuracy or safety."

def registry():
    with REGISTRY.open(encoding="utf-8") as f:
        return json.load(f)

def profile(name):
    return registry()["profiles"][name]

def compiled_modules(p):
    return {role:module for role,module in p["modules"].items()
            if "kind" in module}

def demo(path):
    p=profile("budget")
    mods=compiled_modules(p)
    sid="0000000000000001"
    rows=[]
    def add(kind, **fields):
        i=len(rows)
        rows.append(dict(schema=1,session=sid,seq=i,t_us=i*20000,kind=kind,
                         status="read_ok",**fields))
    meta={}
    for m in mods.values():
        k=m["kind"]
        meta[k+"_addr"]=m["default_address"]
        meta[k+"_period_us"]=m["period_us"]
    add("boot",fw=p["firmware"],profile="budget",synthetic=True,
        drivers={role:m["driver"] for role,m in mods.items()},**meta)
    add("o2_key",key_hex="0102")
    add("bme_trim",trim_88_hex="00"*26,trim_e1_hex="00"*7)
    add("init",sdp_ready=True,o2_ready=True,bme_ready=True)
    add("sdp",scheduled_us=80000,missed_slots=0,dp_raw=0,dp_scale=60,dp_pa=0,
        sensor_temp_raw=4000,sensor_die_temp_c=20)
    add("o2",requested_us=0,missed_slots=0,warming_up=True,raw_hex="010203")
    add("bme",requested_us=0,missed_slots=0,pressure_adc=400000,temperature_adc=500000,humidity_adc=20000)
    with Path(path).open("x",encoding="utf-8",newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row)+"\n")

def inspect_profile(name,path):
    p=profile(name)
    report={"profile_requested":name,"profile_status":p["status"],"notice":NOTICE,
            "sensor_identity_verified":False,"human_use_approved":False}
    if not p["firmware"]:
        report.update(result="unsupported_profile",issues=["no compiled configuration for this profile"])
        return report
    mods=compiled_modules(p)
    counts=collections.Counter()
    good=collections.Counter()
    ready={}
    issues=[]
    boot=None
    session=None
    prev_seq=None
    prev_time=None
    # Stream bounded lines without loading an unbounded file or per-record state.
    with Path(path).open("rb") as f:
        while True:
            line=f.readline(4097)
            if not line:
                break
            if len(line)>4096:
                counts["malformed"]+=1
                while line and not line.endswith(b"\n"):
                    line=f.readline(4097)
                continue
            if not line.endswith(b"\n"):
                counts["malformed"]+=1
                break
            try:
                r=json.loads(line.decode("utf-8"),parse_constant=reject_constant)
                valid=check_record(r)
            except (UnicodeError, ValueError, OverflowError, RecursionError):
                valid=False
            if not valid:
                counts["malformed"]+=1
                continue
            counts["records"]+=1
            if session is None:
                session=r["session"]
                if r["kind"]!="boot" or r["seq"]!=0:
                    counts["partial_session"]+=1
            if r["session"]!=session:
                counts["foreign_session_records"]+=1
                continue
            if prev_seq is not None:
                if r["seq"]!=prev_seq+1:
                    counts["sequence_discontinuities"]+=1
                if r["t_us"]<prev_time:
                    counts["time_reversal"]+=1
            prev_seq,prev_time=r["seq"],r["t_us"]
            if r["status"]!="read_ok":
                counts["fault_or_edge_records"]+=1
            if UINT(r.get("missed_slots")):
                counts["missed_slots"]+=r["missed_slots"]
            if r.get("warming_up") is True:
                counts["warming_records"]+=1
            kind=r["kind"]
            if kind=="boot":
                counts["boot_records"]+=1
                if boot is None:
                    boot=r
                continue
            if kind=="init":
                counts["init_records"]+=1
                if r["status"]=="read_ok":
                    ready={k:r[k+"_ready"] for k in ("sdp","o2","bme")}
                continue
            if kind in {"sdp","o2","bme","o2_key","bme_trim"}:
                if kind in {"sdp","o2","bme"} and not counts["init_records"]:
                    counts["samples_before_init"]+=1
                if r["status"]=="read_ok":
                    good[kind]+=1
    metadata="missing_boot"
    if boot:
        if boot.get("fw")=="0.2.0-bench":
            metadata="legacy_without_driver_declaration"
            issues.append("legacy firmware: declared profile cannot be verified")
        elif boot.get("fw")!=p["firmware"] or boot.get("profile")!=name:
            metadata="firmware_profile_mismatch"
            issues.append("declared firmware/profile mismatch")
        elif boot.get("drivers")!={r:m["driver"] for r,m in mods.items()}:
            metadata="driver_declaration_mismatch"
            issues.append("declared driver map mismatch")
        elif any(type(boot.get(m["kind"]+"_addr")) is not int or
                 boot[m["kind"]+"_addr"] not in m["addresses"] or
                 type(boot.get(m["kind"]+"_period_us")) is not int or
                 boot[m["kind"]+"_period_us"]!=m["period_us"] for m in mods.values()):
            metadata="address_or_schedule_mismatch"
            issues.append("address/schedule differs from supported profile")
        else:
            metadata="declared_profile_matches"
    else:
        issues.append("boot record missing")
    if counts["boot_records"]!=1 or counts["init_records"]!=1:
        issues.append("need exactly one boot and one init record")
    for key in ("malformed","partial_session","foreign_session_records","sequence_discontinuities",
                "time_reversal","fault_or_edge_records","missed_slots","samples_before_init"):
        if counts[key]:
            issues.append(f"{key}: {counts[key]}")
    role_results={}
    for role,m in mods.items():
        kind=m["kind"]
        observed=ready.get(kind) is True and good[kind]>0
        if not observed:
            issues.append(f"{role}: no ready plus read_ok observation")
        role_results[role]={"declared_driver":m["driver"],"raw_read_ok_records":good[kind],
                            "init_ready":ready.get(kind),"raw_transport_observed":observed}
    if not good["o2_key"]:
        issues.append("no successful O2 key read")
    if not good["bme_trim"]:
        issues.append("no successful BME trim read")
    synthetic=bool(boot and boot.get("synthetic") is True)
    report.update(metadata=metadata,roles=role_results,counts=dict(counts),
                  result="incomplete_or_mismatch" if issues else
                         "synthetic_demo_only" if synthetic else "declared_bench_transport_observed",
                  synthetic_marked=synthetic,issues=issues)
    return report

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("list")
    show=sub.add_parser("show");show.add_argument("profile",choices=registry()["profiles"])
    check=sub.add_parser("check");check.add_argument("profile",choices=registry()["profiles"]);check.add_argument("log")
    d=sub.add_parser("demo");d.add_argument("log")
    args=parser.parse_args()
    try:
        if args.command=="demo":
            demo(args.log)
            print("Synthetic-only log created; "+NOTICE)
            return 0
        if args.command=="list":
            out={k:v["status"] for k,v in registry()["profiles"].items()}
        elif args.command=="show":
            out={"notice":NOTICE,"platform":registry()["platform"],"profile":args.profile,**profile(args.profile)}
        else:
            out=inspect_profile(args.profile,args.log)
        print(json.dumps(out,indent=2,ensure_ascii=True,sort_keys=True))
        return 2 if args.command=="check" and out["issues"] else 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print(f"Error: {e}",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
