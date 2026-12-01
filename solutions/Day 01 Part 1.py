import aoc
contents = aoc.get_input(2026, 1).strip()
del aoc

# ---

lines = list(map(int, contents.split("\n")))

c = {k: lines.count(k) for k in set(lines)}
print(c)

top3 = sorted(c.items(), key=lambda x: -x[1])

t3 = [t[0] for t in top3]

print(t3[0]*t3[1]*t3[2])