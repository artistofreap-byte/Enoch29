"""ENOCH-29 Phase 12: annual solar-position model for Jerusalem.

This is a reproducible NOAA-style approximation, not an ancient observation
record and not a reconstruction of exact gate azimuth boundaries.
"""
from __future__ import annotations
import csv, json, math
from pathlib import Path
from datetime import date, timedelta
LATITUDE=31.8
LONGITUDE=35.2
YEAR=2025
OUT=Path(__file__).resolve().parents[1]/"results"
MARKERS={"winter_solstice":355,"spring_equinox":80,"summer_solstice":172,"autumn_equinox":266}

def solar_declination(day_of_year:int)->float:
    gamma=2*math.pi/365*(day_of_year-1)
    return (0.006918-0.399912*math.cos(gamma)+0.070257*math.sin(gamma)
            -0.006758*math.cos(2*gamma)+0.000907*math.sin(2*gamma)
            -0.002697*math.cos(3*gamma)+0.00148*math.sin(3*gamma))

def sunrise_sunset(day_of_year:int):
    dec=solar_declination(day_of_year); lat=math.radians(LATITUDE)
    # Standard apparent sunrise/sunset altitude, in degrees.
    h0=math.radians(-0.833)
    c=(math.sin(h0)-math.sin(lat)*math.sin(dec))/(math.cos(lat)*math.cos(dec))
    c=max(-1.0,min(1.0,c)); ha=math.acos(c)
    daylight=2*math.degrees(ha)/15
    # Azimuth clockwise from true north, evaluated at apparent horizon.
    az=math.degrees(math.acos(max(-1.0,min(1.0,(math.sin(dec)-math.sin(lat)*math.sin(h0))/(math.cos(lat)*math.cos(h0))))))
    sunrise=az; sunset=360-az
    return sunrise,sunset,daylight,math.degrees(dec)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    start=date(YEAR,1,1); rows=[]
    for i in range(365):
        d=start+timedelta(days=i); sr,ss,dl,dec=sunrise_sunset(i+1)
        rows.append({"date":d.isoformat(),"day_of_year":i+1,"sunrise_azimuth_deg":round(sr,3),"sunset_azimuth_deg":round(ss,3),"daylight_hours":round(dl,3),"declination_deg":round(dec,3)})
    with (OUT/"phase12_annual_solar_data.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    seasonal=[]
    for name,doy in MARKERS.items():
        sr,ss,dl,dec=sunrise_sunset(doy)
        seasonal.append({"marker":name,"day_of_year":doy,"sunrise_azimuth_deg":round(sr,2),"sunset_azimuth_deg":round(ss,2),"daylight_hours":round(dl,2),"declination_deg":round(dec,2)})
    with (OUT/"phase12_seasonal_comparison.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=seasonal[0].keys()); w.writeheader(); w.writerows(seasonal)
    report={"phase":12,"year":YEAR,"location":{"latitude":LATITUDE,"longitude":LONGITUDE,"name":"Jerusalem (approximate)"},"daily_observations":len(rows),"seasonal_markers":seasonal,"method":"NOAA-style fractional-year solar declination approximation; apparent sunrise/sunset altitude -0.833 degrees","limitations":["Seasonal marker days are approximate day-of-year proxies, not exact astronomical instants.","Azimuths are modern modeled horizon positions, not measured ancient gate boundaries.","This model does not validate the historical interpretation of 1 Enoch or establish a Cicada 3301 connection."],"all_checks_passed":len(rows)==365 and all(0<=r['sunrise_azimuth_deg']<180 and 180<r['sunset_azimuth_deg']<=360 for r in rows)}
    (OUT/"phase12_research_summary.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    (OUT/"phase12_validation.json").write_text(json.dumps({"all_checks_passed":report["all_checks_passed"],"daily_observations":len(rows),"seasonal_markers":len(seasonal)},indent=2),encoding="utf-8")
    (OUT/"phase12_validation_report.txt").write_text(f"ENOCH-29 PHASE 12\nAll checks passed: {report['all_checks_passed']}\nDaily observations: {len(rows)}\n",encoding="utf-8")
    print("ENOCH-29 PHASE 12")
    print("All checks passed:",report["all_checks_passed"])
    print("Daily observations:",len(rows))
    for x in seasonal: print(x["marker"],"| Sunrise:",x["sunrise_azimuth_deg"],"| Sunset:",x["sunset_azimuth_deg"],"| Daylight:",x["daylight_hours"])
    print("Phase 12 research finished.")
if __name__=="__main__": main()
