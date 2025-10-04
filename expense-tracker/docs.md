
---

###  `docs.md`
```markdown
# Documentation

## Assumptions
- Date format is `YYYY-MM-DD`
- Amount is numeric (float allowed)
- Expenses stored in `expenses.json` (no DB used for simplicity)
- ID auto-increments with each entry

## Design
- CLI-based program
- JSON storage for persistence
- Modular CRUD functions
- Summary report calculated dynamically

## Sample Data (expenses.json)
```json
[
  {
    "id": 1,
    "amount": 200,
    "date": "2025-10-04",
    "note": "Groceries",
    "category": "Food"
  }
]
