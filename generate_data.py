"""Creates SYNTHETIC IT support tickets. The delay patterns are built in on purpose."""
import csv, random
from datetime import datetime, timedelta
random.seed(42)
SLA = {"P1": 4, "P2": 8, "P3": 24, "P4": 72}          # target hours to resolve
BASE = {"P1": 2.2, "P2": 4.5, "P3": 13, "P4": 34}     # typical hours
CATS = {"Password/Access": .6, "Software": 1.0, "Hardware": 1.3, "Network": 1.4, "Email": .8}
start = datetime(2026, 1, 1)
with open("tickets.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ticket_id","created_at","category","priority","team","channel","reassignments","resolution_hours","sla_hours","sla_breached","reopened"])
    for i in range(1, 5001):
        t = start + timedelta(days=random.randrange(334), hours=random.randint(8, 19), minutes=random.randrange(60))
        c = random.choices(list(CATS), [30, 25, 18, 15, 12])[0]
        p = random.choices(list(SLA), [5, 15, 50, 30])[0]
        team = {"Network": "Infrastructure", "Hardware": "Field Support"}.get(c, "Service Desk")
        ch = random.choices(["Portal","Email","Phone"], [45, 35, 20])[0]
        r = random.choices([0,1,2,3], [60, 25, 10, 5] if ch != "Email" else [42, 33, 17, 8])[0]
        h = BASE[p] * CATS[c] * (1 + .45*r) * (1.3 if t.weekday() >= 4 else 1) * random.lognormvariate(-.1, .5)
        w.writerow([f"T{i:05d}", t.strftime("%Y-%m-%d %H:%M"), c, p, team, ch, r, round(h, 1), SLA[p], int(h > SLA[p]), int(random.random() < .04 + .03*r)])
