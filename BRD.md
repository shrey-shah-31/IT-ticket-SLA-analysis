# Business Requirements Document: IT Support Ticket Analysis
Practice project. The company, stakeholders and data are assumed.

## 1. Problem
About 1 in 4 support tickets misses its resolution target (SLA). Managers need to know where and why.

## 2. Objective
Find the main causes of SLA breaches and propose actions. Suggested goal: cut the breach rate from 25% to 18% in six months.

## 3. Scope
In: resolved tickets from 1 January to 30 November 2026. Out: live ticket routing, staff performance ratings, cost analysis.

## 4. Stakeholders
| Stakeholder | Need |
|---|---|
| IT support manager | Breach rate and causes |
| Team leads | Problem categories for their team |
| Support agents | Clear assignment rules |
| Employees (users) | Faster resolution |

## 5. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| F1 | Show overall SLA breach rate | Must |
| F2 | Break down breaches by category and priority | Must |
| F3 | Show the effect of reassignments | Must |
| F4 | Compare weekdays and channels | Should |
| F5 | Show the monthly trend | Should |
| F6 | Predict tickets likely to breach | Won't (later) |

## 6. Non-functional requirements
- One command reproduces the analysis.
- Data is checked for duplicate IDs and missing values.
- No personal data is used.

## 7. SLA targets (assumed, hours)
P1: 4, P2: 8, P3: 24, P4: 72 (calendar hours).

## 8. Risks and limits
Synthetic data with built-in patterns, so findings show the method and say nothing about a real company.
