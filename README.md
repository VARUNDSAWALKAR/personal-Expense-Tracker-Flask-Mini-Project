# Personal Expense Tracker — Flask Mini Project

A beginner-friendly Python Flask web application built for the **Unlox AIML Minor Project 6**. It lets students record daily expenses, validates form inputs with friendly error messages, and displays real-time spending totals, category shares, and budget status.

## Project Structure

```text
flask_expense_tracker/
├── app.py                  # Main Flask application with GET & POST routes
├── requirements.txt        # Python dependencies (Flask)
├── vercel.json             # Vercel serverless deployment configuration
├── test_app.py             # Automated route & validation tests
├── README.md               # Setup, testing, and deployment instructions
├── templates/
│   ├── base.html           # Shared navbar and layout
│   ├── index.html          # Homepage with expense form and KPI summary
│   ├── result.html         # Submission summary & updated budget impact
│   ├── expenses.html       # Full expense ledger with category filter
│   └── about.html          # Project overview and route documentation
└── static/
    └── style.css           # Clean, responsive CSS styling
```

## Routes Overview

| Route | Method | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Homepage showing KPI summary, expense form, and 5 most recent entries |
| `/add` | `POST` | Validates form inputs, adds the expense, and displays computed budget impact |
| `/expenses` | `GET` | Displays all expenses with optional `?category=<name>` filtering and breakdown |
| `/about` | `GET` | Explains the project architecture, routes, and validation rules |

## Local Setup & Running Instructions

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application:**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

4. **Run automated tests:**
   ```bash
   python -m unittest test_app.py -v
   ```

## Deploying to GitHub & Vercel

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Flask Personal Expense Tracker"
   git branch -M main
   git remote add origin https://github.com/<your-username>/flask-expense-tracker.git
   git push -u origin main
   ```

2. **Deploy on Vercel:**
   - Sign in at [vercel.com](https://vercel.com) and click **Add New → Project**.
   - Import your `flask-expense-tracker` GitHub repository.
   - Vercel automatically detects `vercel.json` and `requirements.txt`. Click **Deploy**.
   - Note: Because this beginner project uses in-memory Python storage (no external database), new entries persist during a warm serverless instance and reset on cold starts.
