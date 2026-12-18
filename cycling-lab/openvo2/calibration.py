# SPDX-License-Identifier: GPL-3.0-or-later
"""Reference flow calibration; raw and reference flows use the SAME actual conditions."""
from dataclasses import dataclass
import math
from typing import Sequence
from .core import InvalidData, finite, positive

@dataclass(frozen=True)
class FlowCurve:
    # Each pair is (raw actual L/s, verified actual L/s). No endpoint extrapolation.
    points: tuple[tuple[float,float], ...]
    def __post_init__(self):
        if len(self.points) < 3 or self.points[0] != (0.0,0.0):
            raise InvalidData("need zero plus at least two nonzero calibration points")
        for a,b in zip(self.points,self.points[1:]):
            for x in (*a,*b):
                finite(x,"calibration point")
            if not (b[0] > a[0] and b[1] > a[1]):
                raise InvalidData("calibration points must be strictly monotone")
    def correct(self, raw_l_s):
        finite(raw_l_s,"raw flow")
        if raw_l_s < 0 or raw_l_s > self.points[-1][0]:
            raise InvalidData("outside calibrated range")
        for (x0,y0),(x1,y1) in zip(self.points,self.points[1:]):
            if x0 <= raw_l_s <= x1:
                return y0+(y1-y0)*(raw_l_s-x0)/(x1-x0)
        raise InvalidData("calibration lookup failed")

def integrate_actual_l(samples: Sequence[tuple[float,float]], curve: FlowCurve, *, max_gap_s: float) -> float:
    """Trapezoid integral of corrected actual L/s, using actual timestamps.
    Input samples represent an exhalation-only nonnegative, verified flow channel.
    Missing/negative/out-of-range samples reject the integration.
    """
    positive(max_gap_s,"max gap")
    if len(samples) < 2:
        raise InvalidData("at least two samples required")
    prev_t,raw = samples[0]
    finite(prev_t,"time")
    prev_q = curve.correct(raw)
    terms=[]
    for t,raw in samples[1:]:
        dt=finite(t,"time")-prev_t
        if dt <= 0 or dt>max_gap_s+1e-12:
            raise InvalidData("bad timing or dropped flow samples")
        q = curve.correct(raw)
        terms.append(dt*(prev_q+q)/2)
        prev_t,prev_q=t,q
    return math.fsum(terms)
