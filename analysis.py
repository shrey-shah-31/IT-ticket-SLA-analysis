"""Run: python analysis.py  ->  prints findings and builds dashboard.png"""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
df = pd.read_csv("tickets.csv", parse_dates=["created_at"])
assert df.ticket_id.is_unique and not df.isna().any().any(), "data quality check failed"
df["month"] = df.created_at.dt.to_period("M").astype(str)
df["day"] = df.created_at.dt.day_name().str[:3]
print(f"Tickets: {len(df)} | SLA breach rate: {df.sla_breached.mean():.1%} | Median hours: {df.resolution_hours.median():.1f}")
views = [("category","By category"),("priority","By priority"),("reassignments","By reassignments"),("channel","By channel"),("day","By weekday"),("month","By month")]
fig, axes = plt.subplots(3, 2, figsize=(13, 12))
for ax, (col, title) in zip(axes.flat, views):
    s = df.groupby(col).sla_breached.mean() * 100
    if col == "day": s = s.reindex(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
    print(f"\n{title} (% breached)\n{s.round(1).to_string()}")
    ax.bar(s.index.astype(str), s.values, color="#2a78d6"); ax.set_title(f"SLA breach % {title.lower()}")
    ax.tick_params(axis="x", rotation=45 if col in ("month","category") else 0)
fig.suptitle("IT Support Tickets: SLA Dashboard (synthetic data)", fontsize=15); fig.tight_layout(); fig.savefig("dashboard.png", dpi=110)
