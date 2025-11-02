class AdaptiveEngine:
    def __init__(self):
        self.levels = ["Easy", "Medium", "Hard"]

    def next_level(self, current, correct_streak, wrong_streak):
        idx = self.levels.index(current)
        # Rule-based adjustment
        if correct_streak >= 3 and idx < 2:
            idx += 1
        elif wrong_streak >= 2 and idx > 0:
            idx -= 1
        return self.levels[idx]
