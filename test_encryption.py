from encryption import Encryption

enc = Encryption()

password = "Password@123"

encrypted = enc.encrypt(password)

print("Encrypted Password:")
print(encrypted)

print()

print("Decrypted Password:")
print(enc.decrypt(encrypted))