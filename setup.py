"""
setup.py — Run this ONCE to create tables and a demo officer login.

    python setup.py
"""
from werkzeug.security import generate_password_hash
from db import query, get_connection

SCHEMA_FILE = "schema.sql"


def run_schema():
    conn = get_connection()
    cursor = conn.cursor()
    with open(SCHEMA_FILE) as f:
        sql = f.read()
    for statement in sql.split(";"):
        statement = statement.strip()
        if statement:
            cursor.execute(statement)
    conn.commit()
    cursor.close()
    conn.close()
    print("✓ Database tables created.")


def seed_officer():
    existing = query("SELECT id FROM officers WHERE username = %s", ("officer1","officer2"), fetchone=True)
    if existing:
        print("✓ Demo officer already exists (officer1).")
        return
    query(
        "INSERT INTO officers (username, password_hash, full_name, badge_id) VALUES (%s, %s, %s, %s)",
        ("officer1", generate_password_hash("password123"), "Officer Demo Account", "FRSC-0001"),
        commit=True,
    )
    query(
        "INSERT INTO officers (username, password_hash, full_name, badge_id) VALUES (%s, %s, %s, %s)",
        ("officer2", generate_password_hash("password123"), "Officer Demo Account 2", "FRSC-0002"),
        commit=True,
    )
    print("✓ Demo officer created — username: officer1 / password: password123")


if __name__ == "__main__":
    run_schema()
    seed_officer()
    print("\nSetup complete. Run: python app.py")
