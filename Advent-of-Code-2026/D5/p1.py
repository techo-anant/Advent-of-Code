with open("./input.txt", "r") as f:
    data = f.read().split(" ")

print(data)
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

for i in data:
    start = 0
    first = microwave(i, start)
    total.add(first)
    for j in data:
        sec = microwave(j, first)
        total.add(sec)
        for k in data:
            third = microwave(k, sec)
            total.add(third)

print(sum(total))