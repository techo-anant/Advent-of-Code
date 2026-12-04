with open("./input.txt", "r") as f:
    data = [x.strip() for x in f.readlines()]

res = 0

for d in data:

    vocab = set(x for x in d)

    l = len(d)
    i = 0
    maxx = len(vocab)

    if "?" in vocab and len(vocab) > 1:
        maxx -= 1

    curr_pt = {i:"?" for i in range(1, maxx+1)}

    while i < l:
        if d[i] == "?":
            i += 1
        elif curr_pt[(i % maxx)+1] != d[i]:
            if curr_pt[(i % maxx)+1] == "?":
                curr_pt[(i % maxx)+1] = d[i]
                i += 1
            else:
                maxx += 1
                curr_pt = {i:"?" for i in range(1, maxx+1)}
                i = 0
        else:
            i += 1
        
    res += maxx

print(res)