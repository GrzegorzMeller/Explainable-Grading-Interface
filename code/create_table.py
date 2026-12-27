import sqlite3

conn = sqlite3.connect("study.db")

conn.execute("ALTER TABLE participants ADD COLUMN version INTEGER;")

conn.commit()
conn.close()

print("table created.")