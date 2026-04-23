import sqlite3

db_path = "./database/mydb.db"
sql_file = "./database/sql_details.txt"

conn = sqlite3.connect(db_path)

with open(sql_file, "r") as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

print("Database created!")