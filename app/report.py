import sqlite3

DB_PATH = "data/users.db"

def fetch_data(query):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows

def show_user_count():
    rows = fetch_data("SELECT COUNT(*) FROM users")
    print(f"Total users: {rows[0][0]}")

def show_policy_counts():
    rows = fetch_data("""
        SELECT recommended_policy, COUNT(*)
        FROM users
        GROUP BY recommended_policy
    """)

    print("\nPolicy Recommendation Counts:")
    for policy, count in rows:
        print(f"  {policy}: {count}")

def show_latest_users():
    rows = fetch_data("""
        SELECT name, age, income, recommended_policy
        FROM users
        ORDER BY id DESC
        LIMIT 5
    """)

    print("\nLast 5 Users:")
    for r in rows:
        print(f"  Name: {r[0]}, Age: {r[1]}, Income: {r[2]}, Policy: {r[3]}")

def main():
    print("\n--- Insurance Recommender Report ---\n")
    
    show_user_count()
    show_policy_counts()
    show_latest_users()

if __name__ == "__main__":
    main()
