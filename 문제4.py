seat = {
    "김민준": (1, 1),
    "이서연": (1, 2),
    "박지후": (1, 1),
    "최하은": (2, 1)
}

list = {}

for name, sit in seat.items():
    if sit not in list:
        list[sit] = []
    list[sit].append(name)
print(list)

for i, j in list.items():
    if len(j) > 1:
        print(i, j)
                            