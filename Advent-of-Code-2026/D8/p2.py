from math import isqrt

with open("./input.txt", "r") as f:
    data = [x.strip().split(" ") for x in f.readlines()]

seed = data[0][1]

s = int(data[1][2])
s += 100000000000000 # start index in triangular seq with len(seed)
l = int(data[2][2])

res = []


for k in range(l): # for each char in out password
    start = s + k
    while start > len(seed):
        r = start - len(seed)   # get relative start
        i = isqrt(2*r)          # init i
        while i*(i+1) < 2*r:    # find the i for triangular number start
            i += 1
        offset = i - (r - (i*(i+1))//2)     # get the offset of i (inverse)
        start = offset

    res.append(seed[start-1])
    
print("".join(res))
    
