from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip() for x in f.readlines()]

dir = { # this made my life soo hard for the next hour
    "left": [-1, 0],
    "up": [0, -1],
    "dia":[-1, -1],
}

res = 0

def in_bounds(x, y):
    if x < 0 or y < 0:
        return False
    return True

for i in range(1, len(data)):
    for j in range(1, len(data[0])):
        if data[i][j] == "#":
            curr = 1
            x , y = dir["dia"]
            dia_x, dia_y = i + curr * x, j + curr * y
            while in_bounds(dia_x, dia_y):
                if data[dia_x][dia_y] == "#":
                    l_x, l_y = i + curr * dir["left"][0], j + curr * dir["left"][1]
                    u_x, u_y =  i + curr * dir["up"][0], j + curr * dir["up"][1]
                    if data[l_x][l_y] == "#" and data[u_x][u_y] == "#":
                        res += 1
                curr += 1
                dia_x, dia_y = i + curr * x, j + curr * y

print(res)