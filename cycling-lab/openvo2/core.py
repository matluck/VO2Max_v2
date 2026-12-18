# SPDX-License-Identifier: GPL-3.0-or-later
"""Pure, offline gas-exchange model. Not a real-time breath-by-breath device.

Units are explicit: fractions 0..1, volumes L STPD, times seconds, body mass kg.
Input intervals must describe the same expired gas volume and dry gas sample.
No function can establish whether a physical sample meets this requirement.
"""
from dataclasses import dataclass
import math
from typing import Sequence

T_STPD_K = 273.15
P_STPD_HPA = 1013.25

class InvalidData(ValueError):
    """A window cannot be interpreted; never substitute zero for missing data."""

def finite(x: float, name: str) -> float:
    if not math.isfinite(x):
        raise InvalidData(f"{name}: not finite")
    return x

def positive(x: float, name: str) -> float:
    finite(x, name)
    if x <= 0:
        raise InvalidData(f"{name}: must be positive")
    return x

def fraction(x: float, name: str) -> float:
    finite(x, name)
    if not 0 <= x < 1:
        raise InvalidData(f"{name}: fraction must be in [0,1)")
    return x

@dataclass(frozen=True)
class GasConditions:
    temp_c: float
    absolute_pressure_hpa: float
    water_vapor_hpa: float

    def __post_init__(self):
        positive(finite(self.temp_c, "temperature") + 273.15, "absolute temperature")
        positive(self.absolute_pressure_hpa, "absolute pressure")
        finite(self.water_vapor_hpa, "water vapor pressure")
        if not 0 <= self.water_vapor_hpa < self.absolute_pressure_hpa:
            raise InvalidData("water vapor partial pressure outside physical range")

    @property
    def dry_pressure_hpa(self):
        return self.absolute_pressure_hpa - self.water_vapor_hpa

    @property
    def stpd_factor(self):
        return T_STPD_K / (self.temp_c + 273.15) * self.dry_pressure_hpa / P_STPD_HPA

    def to_stpd_l(self, actual_l):
        finite(actual_l, "actual L")
        if actual_l < 0:
            raise InvalidData("negative gas volume")
        return actual_l * self.stpd_factor

    def wet_fraction_to_dry(self, wet):
        return fraction(fraction(wet, "wet fraction") *
                        self.absolute_pressure_hpa / self.dry_pressure_hpa,
                        "dry fraction")

    def moist_air_density_kg_m3(self):
        # Ideal mixture of dry air / water vapor; not a full expired-gas composition model.
        pd_pa = 100 * self.dry_pressure_hpa
        pv_pa = 100 * self.water_vapor_hpa
        return (pd_pa * 0.0289652 + pv_pa * 0.018016) / (8.314462618 * (self.temp_c + 273.15))

@dataclass(frozen=True)
class Interval:
    start_s: float
    end_s: float
    expired_l_stpd: float
    feo2_dry: float
    feco2_dry: float | None = None
    status: str = "ok"
    representative: bool = False
    # status/representative are provided by the acquisition layer; not a validation.
    def __post_init__(self):
        finite(self.start_s, "start")
        finite(self.end_s, "end")
        if self.start_s < 0 or self.end_s <= self.start_s:
            raise InvalidData("invalid interval timestamps")

@dataclass(frozen=True)
class Config:
    kg: float
    fio2_dry: float = 0.2093
    fico2_dry: float = 0.0004
    mode: str = "o2_only"
    assumed_rer: float = 1.0
    def __post_init__(self):
        positive(self.kg, "kg")
        fraction(self.fio2_dry, "inspired O2")
        fraction(self.fico2_dry, "inspired CO2")
        if self.fio2_dry <= 0 or self.fio2_dry + self.fico2_dry >= 1:
            raise InvalidData("invalid inspired gas fractions")
        if self.mode not in ("o2_only", "haldane"):
            raise InvalidData("unknown model")
        positive(self.assumed_rer, "assumed RER")
        if 1 - self.fio2_dry * (1-self.assumed_rer) <= 0:
            raise InvalidData("singular O2-only model")

@dataclass(frozen=True)
class Result:
    start_s: float
    end_s: float
    mode: str
    ve_l_min_stpd: float
    vi_l_min_stpd: float
    feo2_dry: float
    feco2_dry: float | None
    vo2_l_min_stpd: float
    vo2_ml_kg_min: float
    vco2_l_min_stpd: float | None
    rer_measured: float | None
    assumed_rer: float | None
    legacy_unweighted_vo2_l_min: float

def analyze(intervals: Sequence[Interval], cfg: Config) -> Result:
    """Analyze contiguous, matched intervals; refuse invalid or unrepresentative samples."""
    if not intervals:
        raise InvalidData("no intervals")
    prev = intervals[0].start_s
    volumes, o2_products, co2_products, o2_vals = [], [], [], []
    for i in intervals:
        if not math.isclose(i.start_s, prev, rel_tol=0, abs_tol=1e-6):
            raise InvalidData("gap, overlap or out-of-order interval")
        prev = i.end_s
        if i.status != "ok" or not i.representative:
            raise InvalidData("invalid or unrepresentative gas interval")
        v = positive(i.expired_l_stpd, "expired L STPD")
        o2 = fraction(i.feo2_dry, "expired O2 dry")
        volumes.append(v)
        o2_products.append(v * o2)
        o2_vals.append(o2)
        if cfg.mode == "haldane":
            if i.feco2_dry is None:
                raise InvalidData("CO2 required in Haldane mode")
            co2 = fraction(i.feco2_dry, "expired CO2 dry")
            if co2 + o2 >= 1:
                raise InvalidData("invalid expired gas composition")
            co2_products.append(v * co2)

    v = math.fsum(volumes)
    minutes = (intervals[-1].end_s - intervals[0].start_s)/60
    ve = v/minutes
    feo2 = math.fsum(o2_products)/v
    feco2 = vco2 = rer = assumed = None
    if cfg.mode == "haldane":
        feco2 = math.fsum(co2_products)/v
        # Nitrogen + inert gas balance on the same dry basis.
        vi = ve * (1 - feo2 - feco2)/(1 - cfg.fio2_dry - cfg.fico2_dry)
        vo2 = vi*cfg.fio2_dry - ve*feo2
        vco2 = ve*feco2 - vi*cfg.fico2_dry
        if vo2 > 0 and vco2 >= 0:
            rer = vco2/vo2
        else:
            raise InvalidData("nonpositive VO2 or negative VCO2; RER not interpretable")
    else:
        # VI - VE = VO2 - VCO2 = (1 - assumed RER)*VO2.
        # This is explicitly an estimate; do not report an inferred VCO2 as measured.
        assumed = cfg.assumed_rer
        vo2 = ve*(cfg.fio2_dry-feo2)/(1-cfg.fio2_dry*(1-assumed))
        vi = ve+(1-assumed)*vo2
    if not math.isfinite(vo2) or vo2 <= 0 or vi <= 0:
        raise InvalidData("nonpositive or invalid estimated gas uptake")
    # Original aggregation style, for demonstrations only (equal-weight gas samples).
    legacy = ve*(cfg.fio2_dry-math.fsum(o2_vals)/len(o2_vals))
    return Result(intervals[0].start_s, intervals[-1].end_s, cfg.mode, ve, vi,
                  feo2, feco2, vo2, 1000*vo2/cfg.kg, vco2, rer, assumed, legacy)

def rolling(intervals: Sequence[Interval], cfg: Config, window_s=60.0):
    """Yield (start, end, result or None, reason) at full, interval-aligned windows.

    No partial-volume interpolation of a mixed gas interval. No filling gaps.
    A gap or bad record invalidates any window it affects; later clean windows recover.
    """
    positive(window_s, "window seconds")
    for a,b in zip(intervals, intervals[1:]):
        if b.start_s < a.end_s - 1e-6:
            raise InvalidData("overlapping or unordered input")
    for end_index, end in enumerate(intervals):
        start = end.end_s - window_s
        if not intervals or start < intervals[0].start_s - 1e-6:
            continue
        selected = []
        for j in range(end_index, -1, -1):
            item = intervals[j]
            if item.start_s < start - 1e-6:
                break
            selected.append(item)
        selected.reverse()
        if not selected or not math.isclose(selected[0].start_s, start, abs_tol=1e-6, rel_tol=0):
            yield start,end.end_s,None,"window not aligned or missing initial interval"
            continue
        try:
            yield start,end.end_s,analyze(selected,cfg),""
        except InvalidData as exc:
            yield start,end.end_s,None,str(exc)
