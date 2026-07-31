from zxcvbn import zxcvbn
from ai_assistant import ask_ai


class PasswordStrength:

    def analyze(self, password):
        """
        Analyze password strength using zxcvbn.
        """

        result = zxcvbn(password)

        score = result["score"]          # 0 to 4
        guesses = result["guesses"]
        crack_time = result["crack_times_display"]["offline_slow_hashing_1e4_per_second"]
        feedback = result["feedback"]

        return {
            "score": score,
            "guesses": guesses,
            "crack_time": crack_time,
            "warning": feedback["warning"],
            "suggestions": feedback["suggestions"]
        }

    def ai_feedback(self, password):
        """
        Ask AI to explain the password strength.
        """

        prompt = f"""
Analyze this password:

{password}

Explain:
1. Is it weak or strong?
2. Why?
3. How can it be improved?

Keep the explanation simple.
"""

        return ask_ai(prompt)