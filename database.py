import sqlite3
from config import DATABASE_NAME
from encryption import Encryption


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

        # Encryption Object
        self.encryptor = Encryption()

        # Create Tables
        self.create_tables()

    # -------------------------------------------------

    def create_tables(self):

        # Users Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            master_password TEXT

        )
        """)

        # Passwords Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            website TEXT,

            username TEXT,

            password TEXT,

            category TEXT,

            created_date TEXT,

            last_updated TEXT

        )
        """)

        # Activity Logs Table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_logs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            action TEXT,

            date TEXT

        )
        """)

        self.conn.commit()

    # -------------------------------------------------

    def add_password(
        self,
        website,
        username,
        password,
        category,
        created_date,
        last_updated
    ):

        # Encrypt password before saving
        encrypted_password = self.encryptor.encrypt(password)

        self.cursor.execute("""

        INSERT INTO passwords
        (
        website,
        username,
        password,
        category,
        created_date,
        last_updated
        )

        VALUES (?,?,?,?,?,?)

        """,
        (
            website,
            username,
            encrypted_password,
            category,
            created_date,
            last_updated
        ))

        self.conn.commit()

    # -------------------------------------------------

    def get_passwords(self):

        self.cursor.execute("SELECT * FROM passwords")

        rows = self.cursor.fetchall()

        decrypted_rows = []

        for row in rows:

            row = list(row)

            row[3] = self.encryptor.decrypt(row[3])

            decrypted_rows.append(tuple(row))

        return decrypted_rows

    # -------------------------------------------------

    def delete_password(self, password_id):

        self.cursor.execute(
            "DELETE FROM passwords WHERE id=?",
            (password_id,)
        )

        self.conn.commit()

    # -------------------------------------------------

    def update_password(
        self,
        password_id,
        website,
        username,
        password,
        category
    ):

        encrypted_password = self.encryptor.encrypt(password)

        self.cursor.execute("""

        UPDATE passwords

        SET

        website=?,

        username=?,

        password=?,

        category=?

        WHERE id=?

        """,
        (
            website,
            username,
            encrypted_password,
            category,
            password_id
        ))

        self.conn.commit()

    # -------------------------------------------------

    def search(self, keyword):

        self.cursor.execute("""

        SELECT *

        FROM passwords

        WHERE

        website LIKE ?

        OR username LIKE ?

        OR category LIKE ?

        """,
        (
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%"
        ))

        rows = self.cursor.fetchall()

        result = []

        for row in rows:

            row = list(row)

            row[3] = self.encryptor.decrypt(row[3])

            result.append(tuple(row))

        return result

    # -------------------------------------------------

    def log_activity(self, action, date):

        self.cursor.execute("""

        INSERT INTO activity_logs

        (action, date)

        VALUES (?, ?)

        """,
        (
            action,
            date
        ))

        self.conn.commit()

    # -------------------------------------------------

    def close(self):

        self.conn.close()