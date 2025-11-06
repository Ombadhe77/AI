from itertools import combinations, product
from collections import defaultdict


teams = ['A', 'B', 'C', 'D']
time_slots = ['Day1_Morning', 'Day1_Afternoon', 'Day1_Evening',
              'Day2_Morning', 'Day2_Afternoon', 'Day2_Evening']


matches = list(combinations(teams, 2))

domains = {match: time_slots.copy() for match in matches}


def is_consistent(assignment, match, time_slot):
    team1, team2 = match

    for scheduled_match, scheduled_time in assignment.items():
        if scheduled_time == time_slot:
            # Constraint 1: only one match per time slot
            return False

        if team1 in scheduled_match or team2 in scheduled_match:
            if scheduled_time == time_slot:
                # Constraint 2: a team can't play twice in the same time slot
                return False

    return True



def backtrack(assignment):
    if len(assignment) == len(matches):
        return assignment

    unassigned = [m for m in matches if m not in assignment][0]

    for time in domains[unassigned]:
        if is_consistent(assignment, unassigned, time):
            assignment[unassigned] = time
            result = backtrack(assignment)
            if result:
                return result
            del assignment[unassigned]

    return None



solution = backtrack({})


if solution:
    print("Schedule:")
    for match, time in sorted(solution.items(), key=lambda x: x[1]):
        print(f"Match {match[0]} vs {match[1]} -> {time}")
else:
    print("No valid schedule found.")
