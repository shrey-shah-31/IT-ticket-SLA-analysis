# User stories and acceptance criteria
**US1.** As an IT manager, I want the breach rate by category, so that I can focus on the worst areas.
- Given ticket data, when the analysis runs, then each category shows its breach percentage.

**US2.** As a team lead, I want to see breaches by number of reassignments, so that I can improve routing.
- Rates are shown for 0, 1, 2 and 3 reassignments.

**US3.** As a support manager, I want breaches by weekday, so that I can plan staffing.
- All seven days are shown in calendar order.

# Traceability
| Requirement | Story | Where delivered |
|---|---|---|
| F1 | US1 | queries.sql 1, analysis.py |
| F2 | US1 | queries.sql 2 and 4 |
| F3 | US2 | queries.sql 3, dashboard.png |
| F4, F5 | US3 | dashboard.png |
