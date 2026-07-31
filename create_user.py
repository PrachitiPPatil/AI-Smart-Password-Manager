from master_password import MasterPassword

mp = MasterPassword()

mp.create_master_account(
    "admin",
    "Admin@123"
)

print("New user created successfully!")