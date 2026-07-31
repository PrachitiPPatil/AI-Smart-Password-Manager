import csv
from database import Database


class ExportCSV:

    def __init__(self):
        self.db = Database()

    def export(self):

        passwords = self.db.get_passwords()

        with open("passwords.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Website",
                "Username",
                "Password",
                "Category"
            ])

            for row in passwords:

                writer.writerow([
                    row[1],
                    row[2],
                    row[3],
                    row[4]
                ])

        return "passwords.csv"