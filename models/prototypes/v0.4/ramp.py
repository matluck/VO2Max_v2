"""VO2Max_v2 · NEW · GPL-3.0 · synthetic bench data only. No device I/O."""
import csv
from collections import deque
from math import cos, sin, pi, log, exp, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HZ = 50
WINDOW = 30
RHO = 1.20
# Effective areas in mm² as in V0.3. T400 is a transfer curve, not a CAD model.
K = {'FW26_19': 1/sqrt((4/(pi*19**2))**2-(4/(pi*26**2))**2),
     'V02': 1/sqrt(80**-2-120**-2), 'T400': 360/.06*sqrt(RHO/800)}

def alpha(t90):
    if t90 < 0:
        raise ValueError('T90 must be non-negative')
    return 1-exp(-log(10)/(HZ*t90)) if t90 else 1.

def source(slope=25, vmax=125, pattern='front'):
    """60 s baseline, 150 to 400 W, 60 s recovery. No physiology model."""
    duration = 15000/slope
    phase = 0.
    for i in range(-60*HZ,round((duration+60)*HZ)):
        t = i/HZ
        x = max(0,t/duration) if t < duration else 0.
        ve = 35+(vmax-35)*x
        f = 22+28*x
        phase = (phase+f/60/HZ)%1
        u = phase/.60
        q = ve*pi/1.2*sin(pi*u) if u < 1 else 0.
        # Fractional O2 deficit. A cosine has zero flow-weighted mean over a half-sine.
        delta = (.045-.008*x)*(1-(.65 if pattern=='front' else 0)*cos(pi*u))
        yield t,150+250*x,q,delta

def run(head='T400',chamber=1.,t90=15.,step=.0015,slope=25,vmax=125,pattern='front',mode='continuous'):
    if mode not in ('continuous','batch'):
        raise ValueError('unknown mixer')
    if chamber < 0 or step < 0 or slope<=0 or vmax<=35 or pattern not in ('front','flat'):
        raise ValueError('invalid scenario')
    gain=alpha(t90)
    q1=.06*K[head]*sqrt(2/RHO)
    outside=0
    peak_pa=0.
    active=False
    last=deque([0.]*4,maxlen=4)
    mixed=sensor=0.
    mass=volume=0.
    samples=deque(maxlen=10*HZ)
    sums=[0.]*5
    series=[]
    end=round(15000/slope*HZ)/HZ
    # Hold the last mixed gas between pulses. No inlet gas enters at zero flow.
    for i,(t,w,q,deficit) in enumerate(source(slope,vmax,pattern)):
        p=(q/q1)**2
        if 0<=t<end:
            outside+=int(p>500)
            peak_pa=max(peak_pa,p)
        last.append(min(500.,p))
        measured=0.
        if active:
            measured=q1*sqrt(last[-1])
            if max(list(last)[1:])<=1:
                active=False
        elif min(list(last)[1:])>=1:
            active=True
            measured=q1*sum(sqrt(v) for v in last)
        if mode=='batch':
            # Ideal external comparator: sample the flow-weighted fraction of a
            # completed pulse, holding it until the next sample. Not firmware.
            if q:
                mass+=q*deficit
                volume+=q
            elif volume:
                mixed=mass/volume
                mass=volume=0.
        elif q:
            mixed+=(deficit-mixed)*(1-exp(-q/(60*HZ*chamber)) if chamber else 1.)
        sensor+=gain*(mixed-sensor)
        y=.2093-round((.2093-sensor)/step)*step if step else sensor
        # Diagnostic only. Correct the trend with an assumed T90 of 15 s.
        # Adjacent trailing 5 s averages limit noise amplification.
        samples.append(y)
        if i%HZ==0:
            trend=0.
            if len(samples)==10*HZ:
                a=list(samples)
                trend=(sum(a[5*HZ:])-sum(a[:5*HZ]))/(5*HZ*5)
        correction=15/log(10)*trend
        sums[0]+=q*deficit
        sums[1]+=measured*y
        sums[2]+=measured*(y+correction)
        sums[3]+=q
        sums[4]+=measured
        if (i+1)%HZ==0:
            series.append((round(t+1/HZ),w,*[v/HZ for v in sums]))
            sums=[0.]*5
    # Same complete trailing windows for all variants. No baseline or recovery samples.
    block=[r for r in series if WINDOW<=r[0]<=end]
    if not block:
        raise ValueError('ramp shorter than analysis window')
    means=[]
    for r in block:
        j=r[0]+60
        means.append((r[0],*[sum(row[k] for row in series[j-WINDOW:j])/WINDOW for k in (2,3,4)]))
    ref,raw,adj=[max(row[k] for row in means) for k in (1,2,3)]
    result=[head,mode,chamber if mode=='continuous' else '',t90,round(step*100,4),slope,vmax,pattern,round(peak_pa,2),outside,
            'OUT_OF_RANGE' if outside else 'IN_RANGE',round(ref,5)]
    for v in (raw,adj):
        result+=['',''] if outside else [round(v,5),round(100*(v/ref-1),3)]
    return result,series,means

HEADER='head mode chamber_L T90_s step_vol_pct slope_W_min VE_end_L_min pattern max_Pa outside_samples status ref_L_min raw_L_min raw_pct trial_L_min trial_pct'.split()

def save(name,header,rows):
    with (ROOT/name).open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)

def scenarios():
    for head in K:
        for vmax in (125,160):
            yield dict(head=head,vmax=vmax)
    for chamber in (.25,1.,2.):
        for t90 in (1.,7.5,15.):
            for step in (0.,.001,.0015):
                if (chamber,t90,step)!=(1.,15.,.0015):
                    yield dict(chamber=chamber,t90=t90,step=step)
    for slope in (15,30):
        yield dict(slope=slope)
    for slope in (15,25,30):
        for t90 in (1.,15.):
            for step in (0.,.001,.0015):
                yield dict(mode='batch',slope=slope,t90=t90,step=step)
    yield dict(pattern='flat')
    yield dict(pattern='flat',mode='batch')
    yield dict(chamber=0.,t90=0.,step=0.)

if __name__=='__main__':
    save('comparison.csv',HEADER,(run(**case)[0] for case in scenarios()))
    result,series,means=run()
    batch=run(mode='batch')[2]
    save('windows.csv',['end_s','reference_L_min','continuous_L_min','trial_L_min','ideal_batch_L_min'],
         ([r[0],*[round(v,5) for v in (*r[1:],b[2])]] for r,b in zip(means,batch)))
    save('trace.csv','end_s last_W reference raw trial true_flow gated_flow'.split(),
         ([r[0],*[round(v,5) for v in r[1:]]] for r in series))
    print(result)
