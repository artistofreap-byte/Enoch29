import csv
from pathlib import Path
from enoch29.calendar_model import month_ranges, historical_gate_totals, user_gate_ranges, season_totals, validate
from enoch29.fibonacci29 import summary
from enoch29.calendar_comparison import comparison

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)

def write_csv(name, rows):
    if not rows:
        return
    with (OUT / name).open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)

validate()
write_csv('enoch_monthly_gate_route.csv', month_ranges())
write_csv('historical_gate_totals.csv', historical_gate_totals())
write_csv('user_computational_gate_blocks.csv', user_gate_ranges())
write_csv('calendar_year_comparison_28_years.csv', comparison(2000, 28))

s = summary()
with (OUT / 'fibonacci_mod29_summary.txt').open('w', encoding='utf-8') as f:
    f.write('FIBONACCI MODULO 29 SUMMARY\n')
    for k, v in s.items():
        if k == 'values_over_calendar':
            f.write(f'{k}: {len(v)} generated values; first 28 = {v[:28]}\n')
        else:
            f.write(f'{k}: {v}\n')
    f.write(f'four_season_totals: {season_totals()}\n')

with (OUT / 'validation_report.txt').open('w', encoding='utf-8') as f:
    f.write('PASS: 12 months sum to 364 days\n')
    f.write(f'PASS: four quarters = {season_totals()} days\n')
    f.write(f'PASS: historical gate totals = {[r["days"] for r in historical_gate_totals()]}\n')
    f.write(f'PASS: user-defined blocks = {[r["days"] for r in user_gate_ranges()]}\n')
    f.write(f'PASS: Fibonacci pair period = {s["period"]}\n')
    f.write(f'PASS: 364 days = {s["complete_periods"]} periods, remainder {s["remainder_steps"]}\n')
print(f'Results written to {OUT}')
