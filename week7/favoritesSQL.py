import sqlite3

db = sqlite3.connect("favorites.db")

db.row_factory = sqlite3.Row

code = input("Code: ")

rows = db.execute(
    "SELECT COUNT(*) AS n FROM favorite WHERE code = ?",
    (code,)
)

row = rows.fetchone()

print(row["n"])

db.close()
