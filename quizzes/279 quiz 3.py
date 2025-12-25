from itertools import permutations
import math

people = {"a": 1, "b": 99, "c": 2, "d": 100}

print(list(permutations(people.keys())))

total_votes = sum(people[key] for key in people)
quota = math.floor(total_votes / 2) + 1

print(total_votes, quota)

for perm in list(permutations(people.keys())):
    count = 0
    pivot = False
    for voter in perm:
        count += people[voter]
        if count >= quota and pivot is False:
            print(f"({voter})", end="  ")
            pivot = True
        else:
            print(f" {voter} ", end="  ")
    print()
