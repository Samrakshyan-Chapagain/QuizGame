from models.question import Question

class TrueFalseQuestion(Question):
    """
    True/False Question class
    """
    def __init__(self, prompt, correct_answer, points=1):
        super().__init__(prompt, points)
        self._answer = correct_answer  # True or False

    def ask(self):
        print(f"\n{self.prompt} (True/False)")
        choice = input("Your answer: ").strip().lower()
        if choice in ["true", "t"]:
            user_answer = True
        elif choice in ["false", "f"]:
            user_answer = False
        else:
            print("Invalid input! Counting as incorrect.")
            return False
        return user_answer == self._answer
