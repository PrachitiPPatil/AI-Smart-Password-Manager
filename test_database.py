from database import Database
from datetime import datetime

db = Database()

today = datetime.now().strftime("%d-%m-%Y")

db.add_password(
    "gmail.com",
    "prachiti@gmail.com",
    "Password@123",
    "Email",
    today,
    today
)

print(db.get_passwords())

db.close()