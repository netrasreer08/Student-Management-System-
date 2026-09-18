# CampusFlow ER Diagram

```mermaid
erDiagram
    STUDENT {
        bigint id PK
        varchar name
        varchar roll_number UK
        varchar email UK
        varchar department
        int year
        datetime created_at
    }
    ASSIGNMENT {
        bigint id PK
        varchar title
        varchar subject
        date deadline
        varchar priority
        varchar status
        datetime created_at
    }
```

The entities are intentionally independent in this mini project so the CRUD workflow is simple to demonstrate.
