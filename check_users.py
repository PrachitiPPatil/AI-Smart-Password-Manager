from database import Database

db = Database()

db.cursor.execute("SELECT * FROM users")

print(db.cursor.fetchall())