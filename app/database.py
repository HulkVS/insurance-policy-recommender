import sqlite3
from pathlib import Path
from typing import Dict

# Path to the SQLite database file
DB_PATH = Path("data") / "users.db"


def get_connection():
    """Creates a database connection and ensures the data folder exists."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    """Initializes the users table if it does not exist."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            has_car INTEGER NOT NULL,
            family_size INTEGER NOT NULL,
            health_conditions INTEGER NOT NULL,
            income REAL NOT NULL,
            recommended_policy TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


def save_user(profile: Dict, policy: str):
    """Saves the user's profile and recommended policy to the database."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users
        (name, age, has_car, family_size, health_conditions, income, recommended_policy)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            profile["name"],
            profile["age"],
            int(profile["has_car"]),
            profile["family_size"],
            int(profile["health_conditions"]),
            profile["income"],
            policy,
        ),
    )

    conn.commit()
    conn.close()
