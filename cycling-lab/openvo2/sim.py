# SPDX-License-Identifier: GPL-3.0-or-later
"""Synthetic gas/volume signals generated from the gas balance, not a physiological model."""
from .core import Interval, Config

def matched_sample(start,end,ve_l_min,vo2_l_min,rer,*,include_co2=True,status="ok",representative=True, cfg=None):
    cfg = cfg or Config(75)
    vi = ve_l_min + (1-rer)*vo2_l_min
    feo2=(vi*cfg.fio2_dry-vo2_l_min)/ve_l_min
    feco2=(vi*cfg.fico2_dry+rer*vo2_l_min)/ve_l_min
    return Interval(start,end,ve_l_min*(end-start)/60,feo2,feco2 if include_co2 else None,status,representative)

def demo():
    # Assumed steady mixed gas per interval, RER deliberately varies by stage.
    # Dataset includes one deliberately bad interval; not actual cycling measurements.
    stages=[("easy",160,50,2.0,0.85),("moderate",225,65,2.8,0.90),
            ("hard",290,85,3.8,1.0),("very_hard",340,105,4.4,1.10)]
    samples=[]
    truth=[]
    for n,(name,power,ve,vo2,rer) in enumerate(stages):
        for j in range(6):
            start=n*120+j*20
            # Keep goal VO2 constant but vary ventilation, hence O2 fraction.
            q=ve * (0.8 if j%2==0 else 1.2)
            status="dropout" if n==1 and j==2 else "ok"
            samples.append(matched_sample(start,start+20,q,vo2,rer,status=status))
            truth.append((start,start+20,name,power,vo2,rer,status))
    return samples,truth
