import csv
import datetime
import random
import pandas as pd
import matplotlib.pyplot as plt
from team_class import Team
from scheduler import Tournament, Standings

def save_schedule_to_csv(matches, filename="tournament_schedule.csv"):
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Match ID", "Team A", "Team B", "Date", "Venue", "Result"])
        for i, match in enumerate(matches, 1):
            writer.writerow([i, match.team_a.name, match.team_b.name, match.date.strftime("%Y-%m-%d"), match.venue, match.result if match.result else "Scheduled"])
    print(f"Schedule saved to {filename}")

def save_standings_to_txt(teams, filename="standings.txt"):
    ranked_teams = Standings.calculate_rankings(teams)
    with open(filename, "w") as file:
        file.write("Rank\tTeam\tWins\tLosses\tPoints\n")
        for i, team in enumerate(ranked_teams, 1):
            file.write(f"{i}\t{team.name}\t{team.wins}\t{team.losses}\t{team.points}\n")
    print(f"Standings saved to {filename}")

def generate_visualizations(teams):
    # Pandas Standings
    data = {
        "Team": [t.name for t in teams],
        "Wins": [t.wins for t in teams],
        "Losses": [t.losses for t in teams],
        "Points": [t.points for t in teams]
    }
    df = pd.DataFrame(data)
    df = df.sort_values(by=["Points", "Wins"], ascending=False)
    print("\n--- PANDAS STANDINGS DATAFRAME ---")
    print(df)

    # Matplotlib Point Distribution
    plt.figure(figsize=(10, 6))
    plt.bar(df["Team"], df["Points"], color='skyblue')
    plt.xlabel("Teams")
    plt.ylabel("Points")
    plt.title("Tournament Standings - Points Distribution")
    plt.savefig("points_distribution.png")
    print("Points distribution chart saved to 'points_distribution.png'")

def main():
    print("--- SPORTS TOURNAMENT SCHEDULER ---")
    
    # 1. Setup Tournament
    t_name = "Cricket League 2025"
    tournament = Tournament(t_name)
    
    # 2. Add Teams
    team_names = ["Team A", "Team B", "Team C", "Team D", "Team E", "Team F", "Team G", "Team H"]
    for name in team_names:
        tournament.add_team(Team(name))
    
    print(f"Tournament: {t_name}")
    print(f"Total Teams: {len(tournament.teams)}")
    
    # 3. Generate Schedule
    start_date = datetime.date(2025, 10, 15)
    tournament.generate_schedule(start_date)
    
    # Save Initial Schedule
    save_schedule_to_csv(tournament.matches)
    
    print("\n--- SIMULATING MATCHES ---\n")
    # 4. Simulate Results (for demo purposes)
    # Simulate first half of matches
    matches_to_play = len(tournament.matches) // 2 
    for i in range(matches_to_play):
        match = tournament.matches[i]
        # Random scores for simulation
        score_a = random.randint(100, 200)
        score_b = random.randint(100, 200)
        tournament.record_match_result(match, score_a, score_b)
        
    # 5. Show Standings
    Standings.display_leaderboard(tournament.teams)
    save_standings_to_txt(tournament.teams)
    
    # 6. Visualizations
    generate_visualizations(tournament.teams)

if __name__ == "__main__":
    main()
