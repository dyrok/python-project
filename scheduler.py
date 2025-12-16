import datetime

class Match:
    def __init__(self, team_a, team_b, date, venue):
        self.team_a = team_a
        self.team_b = team_b
        self.date = date
        self.venue = venue
        self.result = None
        self.score_a = 0
        self.score_b = 0

    def set_result(self, score_a, score_b):
        self.score_a = score_a
        self.score_b = score_b
        
        if score_a > score_b:
            self.result = self.team_a
            self.team_a.update_stats("win", score_a)
            self.team_b.update_stats("loss", score_b)
        elif score_b > score_a:
            self.result = self.team_b
            self.team_b.update_stats("win", score_b)
            self.team_a.update_stats("loss", score_a)
        else:
            self.result = "Draw"
            self.team_a.update_stats("draw", score_a)
            self.team_b.update_stats("draw", score_b)

    def __str__(self):
        result_str = f"Result: {self.team_a.name} {self.score_a} - {self.team_b.name} {self.score_b}" if self.result else "Scheduled"
        return f"{self.team_a.name} vs {self.team_b.name} on {self.date} at {self.venue} ({result_str})"

class Tournament:
    def __init__(self, name):
        self.name = name
        self.teams = []
        self.matches = []
        self.schedule = []

    def add_team(self, team):
        self.teams.append(team)

    def match_announcement(func):
        def wrapper(*args, **kwargs):
            match = args[1] # accessing match object passed to record_result
            print(f"📢 MATCH UPDATE: {match.team_a.name} vs {match.team_b.name} has concluded!")
            return func(*args, **kwargs)
        return wrapper

    def generate_schedule(self, start_date):
        # Round Robin Scheduling
        if len(self.teams) < 2:
            print("Not enough teams to schedule.")
            return

        date = start_date
        # Simple Round Robin logic: All combinations
        from itertools import combinations
        match_id = 1
        for t1, t2 in combinations(self.teams, 2):
            # Alternate venues or simplified venue logic
            venue = "Stadium A" if match_id % 2 != 0 else "Stadium B"
            match = Match(t1, t2, date, venue)
            self.matches.append(match)
            # Increment date every 2 matches for realism
            if match_id % 2 == 0:
                date += datetime.timedelta(days=1)
            match_id += 1

    @match_announcement
    def record_match_result(self, match, score_a, score_b):
        match.set_result(score_a, score_b)

class Standings:
    @staticmethod
    def calculate_rankings(teams):
        # Sort by points (descending), then by wins (descending)
        # Using lambda for sorting key
        sorted_teams = sorted(teams, key=lambda t: (t.points, t.wins), reverse=True)
        return sorted_teams

    @staticmethod
    def display_leaderboard(teams):
        ranked_teams = Standings.calculate_rankings(teams)
        print("\n--- LEADERBOARD ---")
        print(f"{'Rank':<5} {'Team':<20} {'Wins':<5} {'Losses':<7} {'Points':<5}")
        for i, team in enumerate(ranked_teams, 1):
             print(f"{i:<5} {team.name:<20} {team.wins:<5} {team.losses:<7} {team.points:<5}")
        return ranked_teams
