from constraint import Problem, AllDifferentConstraint
from itertools import combinations

teams = ['A', 'B', 'C', 'D']
matches = list(combinations(teams, 2))
slots = ['D1_M', 'D1_A', 'D1_E', 'D2_M', 'D2_A', 'D2_E']

problem = Problem()

for match in matches:
    problem.addVariable(match, slots)

def no_team_overlap(*args):
    match_slots = dict(zip(matches, args))
    for slot in set(match_slots.values()):
        teams_in_slot = []
        for match, s in match_slots.items():
            if s == slot:
                teams_in_slot.extend(match)
        if len(set(teams_in_slot)) != len(teams_in_slot):
            return False
    return True

problem.addConstraint(no_team_overlap, matches)

solution = problem.getSolution()

if solution:
    for match, slot in sorted(solution.items(), key=lambda x: x[1]):
        print(f"{match[0]} vs {match[1]} → {slot}")
else:
    print("No solution found.")
