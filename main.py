import csv
import sqlite3
from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parent
CSV_FILE = PROJECT_FOLDER / "users.csv"
DATABASE_FILE = PROJECT_FOLDER / "users.db"


def create_users_table():
    """Set up the local database table if it has not been created yet."""
    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)


def import_users_from_csv():
    """Read users.csv and save valid, new users in SQLite."""
    if not CSV_FILE.exists():
        print(f"Could not find the CSV file: {CSV_FILE.name}")
        return

    added_count = 0
    skipped_count = 0

    try:
        with CSV_FILE.open(mode="r", newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)

            required_columns = {"name", "email"}
            if not reader.fieldnames or not required_columns.issubset(
                {column.strip().lower() for column in reader.fieldnames}
            ):
                print("The CSV file must contain 'name' and 'email' columns.")
                return

            # Use a transaction so the database connection is managed safely.
            with sqlite3.connect(DATABASE_FILE) as connection:
                for row_number, row in enumerate(reader, start=2):
                    name = (row.get("name") or "").strip()
                    email = (row.get("email") or "").strip().lower()

                    if not name or not email or "@" not in email:
                        print(f"Skipping row {row_number}: name or email is invalid.")
                        skipped_count += 1
                        continue

                    cursor = connection.execute("""
                        INSERT OR IGNORE INTO users (name, email)
                        VALUES (?, ?)
                    """, (name, email))

                    if cursor.rowcount == 1:
                        added_count += 1
                    else:
                        print(f"Skipping row {row_number}: email already exists.")
                        skipped_count += 1

    except (OSError, csv.Error) as error:
        print(f"Could not read the CSV file: {error}")
        return
    except sqlite3.Error as error:
        print(f"Database operation failed: {error}")
        return

    print("\nCSV import finished.")
    print(f"New users added: {added_count}")
    print(f"Rows skipped: {skipped_count}")


def show_saved_users():
    """Display the users currently stored in the database."""
    with sqlite3.connect(DATABASE_FILE) as connection:
        users = connection.execute("""
            SELECT id, name, email
            FROM users
            ORDER BY id
        """).fetchall()

    print("\nUSERS IN SQLITE DATABASE")
    print("=" * 45)

    if not users:
        print("There are no users in the database yet.")
        return

    for user_id, name, email in users:
        print(f"{user_id}. {name} — {email}")


def main():
    print("CSV USER IMPORT")
    print("================")
    create_users_table()
    import_users_from_csv()
    show_saved_users()


if __name__ == "__main__":
    main()
