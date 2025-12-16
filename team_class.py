class Team:
    def __init__(self, name):
        self.name = name
        self.wins = 0
        self.losses = 0
        self.draws = 0
        self.points = 0
        self.runs_scored = 0

    def update_stats(self, result, runs=0):
        self.runs_scored += runs
        if result == "win":
            self.wins += 1
            self.points += 2  # Assuming 2 points for a win
        elif result == "loss":
            self.losses += 1
        elif result == "draw":
            self.draws += 1
            self.points += 1  # 1 point for a draw

    def __str__(self):
        return f"{self.name}: {self.wins}W-{self.losses}L-{self.draws}D ({self.points} pts)"
