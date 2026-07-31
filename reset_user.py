from database import Database

db = Database()

db.cursor.execute("DELETE FROM users")
db.conn.commit()

print("All users deleted.")