# Process flow

## As-is (assumed)
```mermaid
flowchart LR
A[User raises ticket] --> B[Service desk reads it] --> C{Right team?}
C -- No --> D[Reassign] --> C
C -- Yes --> E[Resolve] --> F[Close]
```
## To-be (proposed)
```mermaid
flowchart LR
A[User picks category on form] --> B[Auto-route to team] --> C[Alert at 75% of SLA] --> E[Resolve] --> F[Close]
```
