from collections import defaultdict

with open("./input.txt", "r") as f:
    data = [x.strip() for x in f.readlines()]

res = 0

def in_bounds(x, y):
    if x < 0 or x >= len(data) or y < 0 or y >= len(data):
        return False
    return True

for i in range(1, len(data)):
    for j in range(1, len(data[0])):
        if data[i][j] == "#":
            for x in range(1, i+1):
                for y in range(0, i+1):  
                    r_x, r_y = i - y, j - x
                    if in_bounds(r_x, r_y) and data[r_x][r_y] == "#":
                        if in_bounds(r_x - x,r_y+y) and data[r_x - x][r_y+y] == "#"and in_bounds(i - x, j + y) and data[i - x][j + y] == "#":
                            res += 1
                            
                            ## debugging
                            # print(i, j)
                            # print(r_x, r_y)
                            # print(r_x - x,r_y +y)
                            # print(i - x, j + y)
                            # print()

print(res)