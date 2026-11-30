"""ENOCH-29 Phase 11: source-based gate reconstruction and approximate solar model."""
from dataclasses import dataclass, asdict
from datetime import date, timedelta
from pathlib import Path
import csv, json, math

LATITUDE_DEG = 31.8
LONGITUDE_DEG = 35.2
MODULUS = 29
SEEDS = (3, 5)
MONTH_GATE_ROUTE = (4, 5, 6, 6, 5, 4, 3, 2, 1, 1, 2, 3)
MONTH_LENGTHS = (30, 30, 31, 30, 30, 31, 30, 30, 31, 30, 30, 31)

@dataclass(frozen=True)
class Month:
    month: int
    start_day: int
    end_day: int
    days: int
    gate: int
    quarter: int
    seasonal_extra_day: bool

@dataclass(frozen=True)
class SolarDay:
    day_of_year: int
    date: str
    declination_deg: float
    sunrise_azimuth_deg: float
    sunset_azimuth_deg: float
    daylight_hours: float

def months():
    out, start = [], 1
    for m, (n, gate) in enumerate(zip(MONTH_LENGTHS, MONTH_GATE_ROUTE), 1):
        out.append(Month(m, start, start+n-1, n, gate, (m-1)//3+1, m in (3,6,9,12)))
        start += n
    return out

def recurrence_mod29(length=364, seeds=SEEDS, modulus=MODULUS):
    if length < 0 or modulus < 2 or len(seeds) != 2:
        raise ValueError("invalid length, modulus, or seeds")
    seq = [seeds[0] % modulus, seeds[1] % modulus]
    return seq[:length] if length <= 2 else _extend(seq, length, modulus)

def _extend(seq, length, modulus):
    while len(seq) < length:
        seq.append((seq[-1] + seq[-2]) % modulus)
    return seq[:length]

def pair_state_period(seeds=SEEDS, modulus=MODULUS):
    initial = (seeds[0] % modulus, seeds[1] % modulus)
    state = initial
    for n in range(1, modulus*modulus+1):
        state = (state[1], (state[0]+state[1]) % modulus)
        if state == initial:
            return n
    raise RuntimeError("period not found")

def solar_position(day_of_year, latitude_deg=LATITUDE_DEG, year=2025):
    leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    days = 366 if leap else 365
    if not 1 <= day_of_year <= days:
        raise ValueError("day_of_year outside year")
    lat = math.radians(latitude_deg)
    gamma = 2*math.pi/days*(day_of_year-1)
    d = (0.006918 - 0.399912*math.cos(gamma) + 0.070257*math.sin(gamma)
         - 0.006758*math.cos(2*gamma) + 0.000907*math.sin(2*gamma)
         - 0.002697*math.cos(3*gamma) + 0.00148*math.sin(3*gamma))
    zenith = math.radians(90.833)
    ch = (math.cos(zenith)-math.sin(lat)*math.sin(d))/(math.cos(lat)*math.cos(d))
    h = math.acos(max(-1.0, min(1.0, ch)))
    daylight = 2*math.degrees(h)/15
    ca = max(-1.0, min(1.0, math.sin(d)/math.cos(lat)))
    sunrise = math.degrees(math.acos(ca))
    dt = date(year,1,1)+timedelta(days=day_of_year-1)
    return SolarDay(day_of_year, dt.isoformat(), math.degrees(d), sunrise, 360-sunrise, daylight)

def report():
    ms = months()
    qs = [{"quarter": q, "start_day": ms[(q-1)*3].start_day,
           "end_day": ms[q*3-1].end_day,
           "days": sum(x.days for x in ms[(q-1)*3:q*3]),
           "gate_route": [x.gate for x in ms[(q-1)*3:q*3]]} for q in range(1,5)]
    seq = recurrence_mod29()
    checks = {
        "12_months": len(ms)==12,
        "364_days": sum(x.days for x in ms)==364,
        "four_91_day_quarters": all(x["days"]==91 for x in qs),
        "four_seasonal_extra_days": sum(x.seasonal_extra_day for x in ms)==4,
        "six_gate_labels": {x.gate for x in ms}==set(range(1,7)),
        "mod29_pair_period_14": pair_state_period()==14,
        "364_is_26_periods": 364 % pair_state_period()==0
    }
    totals = {str(g): sum(x.days for x in ms if x.gate==g) for g in range(1,7)}
    return {"checks": checks, "all_checks_pass": all(checks.values()),
            "quarters": qs, "gate_day_totals": totals,
            "mod29": {"seeds": list(SEEDS), "modulus": MODULUS,
                      "pair_state_period": pair_state_period(),
                      "first_14_values": seq[:14],
                      "unique_values": sorted(set(seq)), "364_mod_29": 364%29},
            "solar_model": {"location": "Jerusalem (approximate)",
                            "latitude_deg": LATITUDE_DEG, "longitude_deg": LONGITUDE_DEG,
                            "method": "fractional-year declination; sunrise altitude -0.833 degrees",
                            "limitation": "approximate modern geometry, not a precise ephemeris"},
            "interpretive_limit": "The textual gate route, computational six-block model, and modulo-29 recurrence are separate. Similarities do not prove ancient intent or a Cicada 3301 connection."}

def export(output_dir):
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    ms = months()
    with (out/"phase11_monthly_gate_reconstruction.csv").open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=list(asdict(ms[0]).keys())); w.writeheader()
        w.writerows(asdict(x) for x in ms)
    solar=[asdict(solar_position(d)) for d in range(1,366)]
    with (out/"phase11_jerusalem_solar_model.csv").open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=list(solar[0].keys())); w.writeheader(); w.writerows(solar)
    r=report()
    (out/"phase11_validation.json").write_text(json.dumps(r,indent=2),encoding="utf-8")
    lines=["ENOCH-29 PHASE 11 VALIDATION", f"All checks pass: {r['all_checks_pass']}", "", "CHECKS:"]
    lines += [f"- {k}: {v}" for k,v in r["checks"].items()]
    lines += ["", "QUARTERS:"]+[f"- Q{x['quarter']}: days {x['start_day']}-{x['end_day']} = {x['days']}; gates {x['gate_route']}" for x in r["quarters"]]
    lines += ["", f"Gate day totals: {r['gate_day_totals']}", f"Modulo-29 pair period: {pair_state_period()}", "", "CAUTION: "+r["interpretive_limit"]]
    (out/"phase11_validation_report.txt").write_text("\n".join(lines)+"\n",encoding="utf-8")
    return r

if __name__ == "__main__":
    print(json.dumps(export(Path(__file__).resolve().parents[1]/"results"),indent=2))
