import bcrypt
from database import Database


class MasterPassword:

    def __init__(self):
        self.db = Database()

    # ---------------------------------------

    def hash_password(self, password):
        """
        Convert plain password into a secure hash.
        """
        salt = bcrypt.gensalt()

        hashed = bcrypt.hashpw(
            password.encode(),
            salt
        )

        return hashed.decode()

    # ---------------------------------------

    def verify_password(self, password, hashed_password):
        """
        Check whether entered password is correct.
        """
        return bcrypt.checkpw(
            password.encode(),
            hashed_password.encode()
        )

    # ---------------------------------------

    def create_master_account(self, username, password):

        hashed = self.hash_password(password)

        self.db.cursor.execute(
            """
            INSERT INTO users(username, master_password)
            VALUES (?, ?)
            """,
            (username, hashed)
        )

        self.db.conn.commit()

    # ---------------------------------------

    def login(self, username, password):

        self.db.cursor.execute(
            """
            SELECT master_password
            FROM users
            WHERE username=?
            """,
            (username,)
        )

        result = self.db.cursor.fetchone()

        if result is None:
            return False

        stored_hash = result[0]

        return self.verify_password(
            password,
            stored_hash
        )

    # ---------------------------------------

    def account_exists(self):

        self.db.cursor.execute(
            "SELECT COUNT(*) FROM users"
        )

        count = self.db.cursor.fetchone()[0]

        return count > 0