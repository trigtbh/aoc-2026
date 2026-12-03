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
    for (y2, x2) in trees:
        dy = y2 - y
        dx = x2 - x

        if dy <= 0 or dx < 0: continue
        if (y + dy, x + dx) in trees \
            and (y + dy + dx, x + dx - dy) in trees \
            and (y + dy + dx - dy, x + dx - dy - dx) in trees:
            squares += 1

print(squares)