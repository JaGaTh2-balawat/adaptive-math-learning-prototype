import time
from puzzle_generator import PuzzleGenerator
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine

def main():
    print("🎯 Welcome to Math Adventures — Adaptive Learning Game!")
    name = input("Enter your name: ")
    difficulty = input("Choose starting difficulty (Easy / Medium / Hard): ").capitalize()

    generator = PuzzleGenerator()
    tracker = PerformanceTracker()
    engine = AdaptiveEngine()

    correct_streak = wrong_streak = 0

    for i in range(10):  # 10 puzzles per session
        question, answer = generator.generate(difficulty)
        print(f"\nPuzzle {i+1}: {question}")
        start = time.time()
        try:
            user_answer = float(input("Your answer: "))
        except ValueError:
            user_answer = None
        end = time.time()

        is_correct = user_answer == answer
        tracker.record(question, is_correct, end - start, difficulty)

        if is_correct:
            print("✅ Correct!")
            correct_streak += 1
            wrong_streak = 0
        else:
            print(f"❌ Wrong! Correct answer: {answer}")
            wrong_streak += 1
            correct_streak = 0

        difficulty = engine.next_level(difficulty, correct_streak, wrong_streak)

    # Display summary
    summary = tracker.summary()
    print("\n📊 Session Summary:")
    print(f"Name: {name}")
    print(f"Total Questions: {summary['total']}")
    print(f"Correct Answers: {summary['correct']}")
    print(f"Accuracy: {summary['accuracy']}%")
    print(f"Average Time: {summary['avg_time']} sec")
    print(f"Next Recommended Level: {difficulty}")

if __name__ == "__main__":
    main()
