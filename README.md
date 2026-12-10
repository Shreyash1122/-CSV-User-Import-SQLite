# CSV User Import to SQLite

This project takes a simple CSV file of user details, checks each row, and
imports valid records into a local SQLite database. It also displays the
records after the import so the result can be checked from the terminal.

## What it does

- Reads names and email addresses from `users.csv`.
- Checks that the name and email fields are present.
- Normalizes email addresses to lowercase.
- Skips rows with missing or obviously invalid email values.
- Uses a unique constraint to avoid storing the same email twice.
- Shows how many records were added and skipped.
- Displays the users saved in `users.db`.

## Technologies used

- **Python** — application logic.
- **csv** — reads rows from the CSV file.
- **SQLite** — stores the imported user records.
- **SQL** — creates the table and inserts/selects records.

The `csv` and `sqlite3` modules are part of Python's standard library, so no
third-party packages are needed.

## Project files

- `main.py` — creates the table, imports the CSV rows and displays saved users.
- `users.csv` — sample input data.
- `requirements.txt` — notes that no extra packages are required.
- `.gitignore` — keeps local environment files and the generated database out
  of Git.

## How to run

1. Open this folder in PyCharm or a terminal.
2. Make sure `users.csv` is in the same folder as `main.py`.
3. Run:

```bash
python main.py
```

The program creates `users.db` automatically. You can run it again safely:
existing email addresses are skipped instead of being inserted a second time.

## Database design

Table: `users`

| Column | Type | Purpose |
|---|---|---|
| id | INTEGER | Auto-incrementing primary key |
| name | TEXT | User's name |
| email | TEXT | Required unique email address |

## Assumptions and limitations

- The input CSV must have columns named `name` and `email`.
- Email checking is intentionally basic; it checks for a non-empty value
  containing `@`, not full email-address validity.
- Email addresses are converted to lowercase before saving.
- Duplicate emails are skipped. The first record already stored is kept.
- The sample CSV contains fictional example records.

For a production import tool, I would add stronger email validation, a detailed
error report file, automated tests, and a preview step before importing data.
