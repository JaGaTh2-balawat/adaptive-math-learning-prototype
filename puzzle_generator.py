import random

class PuzzleGenerator:
    def __init__(self):
        self.operations = {
            "Easy": ["+", "-"],
            "Medium": ["+", "-", "*"],
            "Hard": ["+", "-", "*", "/"]
        }

    def generate(self, difficulty):
        op = random.choice(self.operations[difficulty])
        if difficulty == "Easy":
            a, b = random.randint(1, 10), random.randint(1, 10)
        elif difficulty == "Medium":
            a, b = random.randint(5, 20), random.randint(2, 15)
        else:  # Hard
            a, b = random.randint(10, 50), random.randint(2, 20)

        question = f"{a} {op} {b}"
        answer = round(eval(question), 2)
        return question, answer
