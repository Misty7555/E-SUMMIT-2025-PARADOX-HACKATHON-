# AI Financial Coach (Streamlit)

A beginner-friendly hackathon project that analyzes bank statements to give budgeting insights, overspend alerts, and a savings goal planner.

## Quick Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then click **'Use sample data'** or upload your own CSV with columns: `date, description, amount` (and optional `type`).

## Features
- Auto-categorization using keyword heuristics
- Budget vs Actual comparison with overspending alerts
- Personalized tips based on your spending patterns
- Savings goal planner with timeline projection
- Works with any simple CSV bank export

## Extend Ideas
- Add OCR to parse PDF statements
- Train a lightweight classifier for categorization
- Enable SMS/WhatsApp reminders with Twilio
- Add authentication and multi-user storage (SQLite/Firebase)
