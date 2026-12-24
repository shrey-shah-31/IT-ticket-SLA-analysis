# IT Support Ticket Analysis
Why do support tickets miss their resolution targets?

> **Practice project on synthetic data** (5,000 generated tickets). The patterns were built into the generator. Created with AI assistance.

## Findings
| Area | Result |
|---|---|
| Overall SLA breach rate | 25.1% |
| Worst categories | Network 46.7%, Hardware 40.3% |
| Reassignments | 12.6% with none, 61.5% with three |
| Weekday | Friday to Sunday about 32-34%, Monday to Thursday about 19% |
| Channel | Email 29.2%, Phone and Portal about 23% |

## Recommendations (to test)
1. Route by category on the ticket form to reduce reassignments.
2. Review Network and Hardware workflows first.
3. Check Friday and weekend staffing.
4. Move users from email to the portal, which asks for the category.
5. Alert the owner when a ticket reaches 75% of its SLA.

[View the interactive Tableau dashboard](https://public.tableau.com/app/profile/shrey.shah4948/viz/ITTicketSLADashboard/ITTicketSLADashboard)

![Tableau dashboard](IT%20Ticket%20SLA%20Dashboard%20.png)

## Files
| File | Purpose |
|---|---|
| BRD.md | Business requirements |
| user_stories.md | Stories, acceptance criteria, traceability |
| process_flow.md | Current and proposed process |
| generate_data.py, tickets.csv | Synthetic data |
| queries.sql | SQL analysis (table name: tickets) |
| analysis.py | Data checks, findings, dashboard |


