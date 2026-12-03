import aoc
contents = aoc.get_input(2026, 3).strip()
del aoc

# ---
lines = contents.split("\n")

maxy = len(lines)
maxx = len(lines[0])

trees = set()
for y in range(maxy):
    for x in range(maxx):
        if lines[y][x] == "#":
            trees.add((y, x))

squares = 0

for (y, x) in trees:
    i = 1
    while (y + i) <= maxy and (x + i) <= maxy:
        if (y + i, x) in trees and (y, x + i) in trees and (y + i, x + i) in trees:
            squares += 1
        i += 1

print(squares)