from password_strength import PasswordStrength

checker = PasswordStrength()

password = input("Enter Password: ")

result = checker.analyze(password)

print("\n========== PASSWORD REPORT ==========")

print("Score (0-4):", result["score"])
print("Guesses:", result["guesses"])
print("Crack Time:", result["crack_time"])
print("Warning:", result["warning"])

print("\nSuggestions:")
for s in result["suggestions"]:
    print("-", s)

print("\n========== AI ANALYSIS ==========")

print(checker.ai_feedback(password))