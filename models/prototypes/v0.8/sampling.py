"""GPL-3.0. Synthetic sensitivity study only. No device I/O."""
import math, csv, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'v0.4'))
import ramp

V=math.pi*9**2*8/1e6  # litres
HZ=ramp.HZ
def trial(data, volume, fraction, lag):
    gain=ramp.alpha(15)
    mixed=sensor=truth=read=0.
    totals=[(0.,0.)]
    for i,(t,_,q,d) in enumerate(data):
        # Delayed control only. Gas at intake is current. No draw at zero flow.
        sample=data[max(0,i-lag)][2]*fraction if q>0 else 0
        mixed+=(d-mixed)*(-math.expm1(-sample/(60*HZ*volume)))
        sensor+=gain*(mixed-sensor)
        if 0<=t<600:
            truth+=q*d
            read+=q*sensor
            if (i+1)%HZ==0:
                totals.append((truth,read))
    assert len(totals)==601
    def peak(j):
        return max((b[j]-a[j])/(30*HZ) for a,b in zip(totals,totals[30:]))
    return peak(0),peak(1)

if __name__=='__main__':
    with open('sampling.csv','w',newline='',encoding='utf8') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('pattern volume_ml fraction_pct control_lag_ms proxy_ref_Lmin proxy_sim_Lmin bias_pct'.split())
        for pattern in ['front','flat']:
            data=list(ramp.source(pattern=pattern))
            assert math.isclose(trial(data,1,1,0)[1],trial(data,V,V,0)[1],rel_tol=1e-10)
            for fraction in [.001,V,.005]:
                for lag in [0,1,2,4]:
                    a,b=trial(data,V,fraction,lag)
                    out.writerow([pattern,round(V*1000,6),round(fraction*100,7),1000*lag/HZ,round(a,5),round(b,5),round(100*(b/a-1),3)])
