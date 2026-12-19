"""VO2Max_v2 · NEW · GPL-3.0 · simulation only, no hardware or human use."""
import csv
from math import pi, sqrt, sin, isclose
from pathlib import Path

OUT = Path(__file__).resolve().parent
DT, LIMIT, GATE = .020, 500., 1.
RHO = 1.20
# Areas in mm². K = effective ideal flow area, not throat area.
def effective(a, b):
    if not a > b > 0:
        raise ValueError("Require A1 > A2 > 0")
    return b / sqrt(1 - (b/a)**2)

FW = effective(pi*26**2/4, pi*19**2/4)
PROBE = effective(120,80)
# Hypothetical transfer function only: 400 Pa at 360 L/min.
TARGET = 360/.06 * sqrt(RHO/(2*400))
MODELS = {"FW26_19":FW, "V02":PROBE, "T400":TARGET}

def pressure(q, k, rho=RHO):
    return rho/2 * (q/(.06*k))**2

def flow(p, k, rho=RHO):
    return .06*k*sqrt(2*p/rho)

def pulse(peak, duration, k, phase, limit=LIMIT):
    """Single positive half-sine. Reproduce start/stop logic for one isolated pulse."""
    history = [0.]*3
    active = False
    total = 0.
    outside = False
    for i in range(round(duration/DT)+6):
        t = i*DT+phase
        q = peak*sin(pi*t/duration) if 0 < t < duration else 0.
        p = pressure(q,k)
        outside |= p > LIMIT
        p = min(limit,p)  # illustrative hard limiter, not claimed sensor behaviour
        last = history+[p]
        if active:
            total += flow(p,k)
            if max(last[1:]) <= GATE:
                break
        elif min(last[1:]) >= GATE:
            active = True
            total = sum(flow(v,k) for v in last)
        history = last[1:]
    return total*DT/60, outside

def rows():
    for model,k in MODELS.items():
        for peak in (20,30,60,120,180,240,300,360,450):
            duration = 1.
            exact = peak*2*duration/(60*pi)
            runs = [pulse(peak,duration,k,i*DT/20) for i in range(20)]
            errors = [(volume/exact-1)*100 for volume,_ in runs]
            yield [model,peak,round(pressure(peak,k),3),sum(o for _,o in runs),
                   round(exact,5),round(min(errors),3),round(max(errors),3)]

def write():
    with (OUT/'pulse.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['model','peak_L_min','peak_Pa','overrange_runs_of_20',
                         'reference_L','min_error_pct','max_error_pct'])
        writer.writerows(rows())
    for name,k in MODELS.items():
        print(name, 'K mm², Q1, Q500 L/min, dp300 Pa:', *(round(x,3) for x in
              (k,flow(1,k),flow(500,k),pressure(300,k))))
    print('FW / V02',round(FW/PROBE,4))

if __name__ == '__main__':
    write()
