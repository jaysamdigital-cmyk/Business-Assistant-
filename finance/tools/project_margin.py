#!/usr/bin/env python3
"""Project profitability for Jaspa Creative (GBP). Standard library only, no network.

Input CSV columns: project, fee_gbp, direct_costs_gbp, est_days, actual_days
Usage: python3 finance/tools/project_margin.py finance/private/projects.csv [--target-day-rate 350]

Reports, per project: effective day rate = (fee - direct costs) / actual days,
days overrun vs estimate, and margin against the target day rate.
Blank or missing values are reported as MISSING, never treated as zero.
"""
import argparse, csv, sys

def num(v):
    v = (v or "").strip().replace("£", "").replace(",", "")
    return float(v) if v else None

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--target-day-rate", type=float, default=350.0)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8")))
    if not rows:
        sys.exit("No rows found.")
    t = a.target_day_rate
    print(f"Target day rate: £{t:,.0f}\n")
    print(f"{'Project':36}{'Fee':>9}{'Direct':>8}{'Est d':>7}{'Act d':>7}{'Overrun':>9}{'£/day':>8}{'vs target':>11}")
    tot_fee = tot_dc = tot_days = 0.0; complete = True
    for r in rows:
        fee, dc, est, act = (num(r.get(k)) for k in ("fee_gbp", "direct_costs_gbp", "est_days", "actual_days"))
        name = (r.get("project") or "?")[:35]
        if None in (fee, dc, act) or act == 0:
            complete = False
            print(f"{name:36}  MISSING data (fee, direct costs or actual days): excluded from totals"); continue
        eff = (fee - dc) / act
        over = f"{(act - est) / est * 100:+.0f}%" if est else "MISSING"
        print(f"{name:36}{fee:>9,.0f}{dc:>8,.0f}{(est or 0):>7}{act:>7}{over:>9}{eff:>8,.0f}{(eff - t) / t * 100:>+10.0f}%")
        tot_fee += fee; tot_dc += dc; tot_days += act
    if tot_days:
        eff = (tot_fee - tot_dc) / tot_days
        print(f"{'TOTAL':36}{tot_fee:>9,.0f}{tot_dc:>8,.0f}{'':>7}{tot_days:>7}{'':>9}{eff:>8,.0f}{(eff - t) / t * 100:>+10.0f}%")
    if not complete:
        print("\nWARNING: some rows had missing data; totals cover complete rows only.")

if __name__ == "__main__":
    main()
