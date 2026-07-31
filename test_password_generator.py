from password_generator import PasswordGenerator

generator = PasswordGenerator()

print("Random Password:")
print(generator.generate_password())

print("\nMemorable Password:")
print(generator.memorable_password())

print("\nAI Password:")
print(generator.ai_password("Banking"))