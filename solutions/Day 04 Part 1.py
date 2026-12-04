import aoc
contents = aoc.get_input(2026, 4).strip()
del aoc

# ---

ret = 0

def attempt(s, n):
    chunks = []
    line = []
    for c in s:
        line.append(c)
        if len(line) == n:
            chunks.append(line)
            line = []
    if line:
        chunks.append(line)

   
    if len(chunks[-1]) != n:
        chunks[-1] = chunks[-1] + [""] * (n - len(chunks[-1]))


    for i in range(n):
        candidates = [line[i] for line in chunks]
        candidates = set(candidates) - {"?", ""}
        if len(candidates) > 1:
            return False

    return True




for line in contents.split("\n"):
    s = line.strip("?")
    if s == "":
        ret += 1
    else:
        minlen = len(set(s) - {"?"})
        for i in range(minlen, len(s)+1):
            if attempt(line, i):
                ret += i
                break

print(ret)
