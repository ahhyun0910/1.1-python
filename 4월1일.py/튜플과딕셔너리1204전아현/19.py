score = {"민수":90, "지영":82, "철수":68}
g = {}

for name, s in score.items():
    if s >= 90:
       g[name] = "A"

    elif s >= 80:
        g[name] = "B"

    else:
        g[name] = "C"

print(g)