from abc import abstractmethod

class Question():
    """
    Abstract base class for all types of questions.
    """
    def __init__(self, prompt, points=1):
        self.prompt = prompt
        self.points = points
        self._answer = None  # private attribute

    @abstractmethod
    def ask(self):
        """
        Ask the question to the user.
        Returns True if the answer is correct, False otherwise.
        """
        pass
