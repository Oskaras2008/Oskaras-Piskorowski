import sqlite3

conn = sqlite3.connect("form_data.db")
cursor = conn.cursor()
cursor.execute
("""
CREATE TABLE IF NOT EXISTS submissions (
id INTEGER PRIMARY KEY AUTOINCREMENT,
Name TEXT,
Email TEXT,
Age TEXT,
Recommend TEXT,
Experience TEXT
Comments Text,
)
""")

conn.commit()
conn.close()
print("Database and table created successfully.")