from collections import deque
import sys
sys.setrecursionlimit(2**31 - 1)

with open("./input.txt", "r") as f:
    data = f.read().split(" ")

def microwave(todo, curr):
    l = [x for x in todo]

    match l[1]:
        case "*":
            curr *= int(l[2])
        case "/":
            curr //= int(l[2])
        case "o":
            curr = int(oct(curr)[2:])
        case "b":
            curr = curr//10
        case _:
            if l[2] == "-":
                curr = int(str(curr).replace(l[1], l[4]))
            else:
                curr *= 10
                curr += int(l[1])
    return curr

total = set()

def to_accept(num):
    if len(str(num)) < 5:
        return True
    return False

q = deque()
q.append(0)

def bfs(ops):
    if not q:
        return
    start = q.popleft()
    for d in ops:
        press = microwave(d, start)
        if to_accept(press):
            if press in total:
                continue
            total.add(press)
            q.append(press)
    return bfs(ops)

bfs(data)
print(sum(total))