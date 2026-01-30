import json
from datetime import datetime
from models.mcq import MultipleChoiceQuestion
from models.truefalse import TrueFalseQuestion

class Quiz:
    def __init__(self, name):
        self.name = name
        self.questions = []

    def load_questions_from_json(self, filepath):
        with open(filepath, "r") as f:
            data = json.load(f)
        for q in data:
            if q["type"] == "mcq":
                question = MultipleChoiceQuestion(
                    prompt=q["prompt"],
                    options=q["options"],
                    correct_option=q["answer"],
                    points=q.get("points", 1)
                )
            elif q["type"] == "truefalse":
                question = TrueFalseQuestion(
                    prompt=q["prompt"],
                    correct_answer=q["answer"],
                    points=q.get("points", 1)
                )
            else:
                continue
            self.questions.append(question)

    def start(self):
        print(f"\nStarting Quiz: {self.name}")
        user_name = input("Enter your name: ").strip()
        score = 0

        for q in self.questions:
            if q.ask():
                print("Correct! ")
                score += q.points
            else:
                print("Incorrect ")

        total = self.total_points()
        print(f"\nQuiz finished! {user_name}, your score: {score}/{total}")

        # Save result
        self.save_result(user_name, score, total)
        # Show leaderboard
        self.show_leaderboard()

    def total_points(self):
        return sum(q.points for q in self.questions)

    # ---------------- Result Tracking ----------------
    def save_result(self, user_name, score, total):
        result = {
            "user": user_name,
            "score": score,
            "total": total,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        try:
            with open("results.json", "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        data.append(result)
        with open("results.json", "w") as f:
            json.dump(data, f, indent=4)
        print("Result saved!")

    def show_leaderboard(self, top=5):
        try:
            with open("results.json", "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            print("No leaderboard data found.")
            return

        # Sort descending by score
        data.sort(key=lambda x: x["score"], reverse=True)
        print("\n🏆 Leaderboard:")
        print("-"*40)
        for i, entry in enumerate(data[:top], 1):
            print(f"{i}. {entry['user']} - {entry['score']}/{entry['total']} ({entry['date']})")
        print("-"*40)
