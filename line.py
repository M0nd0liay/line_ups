from itertools import combinations

def generate_lineups(players, max_points, lineup_size):
    valid_lineups = []
    
    for lineup in combinations(players, lineup_size):
        if sum(lineup) == max_points:
            valid_lineups.append(lineup)
    
    return valid_lineups

# Voorbeeldgegevens
players = [ 1.0, 1.0, 1.0, 1.5, 2.0, 2.5, 3.0, 3.0, 3.0]
max_points = 8.0
lineup_size = 4

result = generate_lineups(players, max_points, lineup_size)
line_up = []

for line in result:
    if line not in line_up:
        line_up.append(line)


for lines in line_up:
    print(lines)


