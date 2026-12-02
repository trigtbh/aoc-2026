import aoc
contents = aoc.get_input(2026, 2).strip()
del aoc

# ---

band = "roygbv"


pos = 0

distance = 0

for c in contents:
    target = band.index(c)
    if target == pos:
        distance += 6
    else:
        distance += (target - pos) % 6
        pos = target

print(distance)