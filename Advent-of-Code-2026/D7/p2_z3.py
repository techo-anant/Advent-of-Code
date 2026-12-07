from z3 import Real, Solver, sat

with open("./input.txt", "r") as f:
# with open("./check.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

cords = {}  


def var(node):
    if node not in cords:
        cords[node] = (Real(node + "_x"), Real(node + "_y"))
    return cords[node]


def preprocess(data, s):
    for x in data:
        nx, ny = var(x[0])
        if "at" in x:
            a, b = map(int, x[3].split(","))
            s.add(nx == a, ny == b)
        elif "from" in x:
            a, b = map(int, x[2].split(","))
            rx, ry = var(x[4])
            s.add(nx == rx + a, ny == ry + b)
        else:
            ax, ay = var(x[3])
            bx, by = var(x[5])
            s.add(2 * nx == ax + bx, 2 * ny == ay + by)


s = Solver()
preprocess(data, s)

# target = "SHOVEL"
target = "X"

if s.check() == sat:
    m = s.model()
    tx, ty = cords[target]
    print(f"part 2: {m.eval(tx)},{m.eval(ty)}")
else:
    print("no solution")