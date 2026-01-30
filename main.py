from services.quizservices import Quiz

def main():
    quiz = Quiz("General Questions")
    quiz.load_questions_from_json("questions.json")
    quiz.start()

if __name__ == "__main__":
    main()
