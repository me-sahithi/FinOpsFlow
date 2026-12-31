import sqlite3

conn = sqlite3.connect("data/finopsflow.db")
tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
).fetchall()

print("Database tables:")
for table in tables:
    print(table[0])

conn.close()
