import pandas as pd
import random
import tkinter

# Class to store player information
class Players:
    def __init__(self, first_name, last_name, salary, projected, position):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary
        self.projected = projected
        self.position = position

    def __str__(self):
        return f"Name: {self.first_name} {self.last_name}, Salary: {self.salary}, Projection: {self.projected}, Position: {self.position}"
def fill_player_array():
  # Only read certain columns
  usecols = ["first_name", "last_name", "salary", "ppg_projection", "position"]
  df = pd.read_csv(r"C:\Users\jmcgo\Downloads\DFF_NBA_cheatsheet_2025-01-22.csv", usecols=usecols)

  PlayerArray = []

   # Copy information into the array
  for index, row in df.iterrows():
       player = Players(row['first_name'], row['last_name'], row['salary'], row['ppg_projection'], row['position'])
       PlayerArray.append(player)
   
  return PlayerArray

def monte_carlo_sim(players, max_salary, num_of_iterations):
    required_positions = ['PG', 'SG', 'SF', 'PF', 'C']
    best_team = None
    highest_projection = 0
    
    for _ in range(num_of_iterations):
        team = []
        used_positions = set()

        while len(team) < 5:  
            chosen_player = random.choice(players)
            if chosen_player.position not in used_positions and len([p for p in team if p.position == chosen_player.position]) < 1:
                team.append(chosen_player)
                used_positions.add(chosen_player.position)

        total_salary = sum(player.salary for player in team)
        total_projection = sum(player.projected for player in team)

        if total_salary <= max_salary and total_projection > highest_projection:
            highest_projection = total_projection
            best_team = team

    return best_team, highest_projection

max_salary = 50000
num_of_iterations = 10000

Players = fill_player_array()

final_team, final_projection = monte_carlo_sim(Players, max_salary, num_of_iterations)

print("Optimal Team = ")
for player in final_team:
   print(f"{player.position}: {player.first_name} {player.last_name}")

print("Projected Points: " + str(final_projection))

