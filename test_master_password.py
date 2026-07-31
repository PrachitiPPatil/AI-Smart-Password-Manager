from master_password import MasterPassword

master = MasterPassword()

if not master.account_exists():

    master.create_master_account(
        "prachiti",
        "Prachiti@123"
    )

    print("Master account created!")

else:
    print("Master account already exists.")

print()

username = input("Username: ")

password = input("Password: ")

if master.login(username, password):
    print("Login Successful ✅")
else:
    print("Wrong Username or Password ❌")