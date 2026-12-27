import sqlite3

conn = sqlite3.connect("study.db")

conn.execute("DROP TABLE IF EXISTS score_history")

conn.commit()
conn.close()

print("score_history removed.")