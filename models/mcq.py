from models.question import Question

class MultipleChoiceQuestion(Question):
    """
    Multiple Choice Question class
    """
    def __init__(self, prompt, options, correct_option, points=1):
        super().__init__(prompt, points)
        self.options = options
        self._answer = correct_option  # 1-based index

    def ask(self):
        print(f"\n{self.prompt}")
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")
        try:
            choice = int(input("Your answer (number): "))
        except ValueError:
            print("Invalid input! Counting as incorrect.")
            return False
        return choice == self._answer
