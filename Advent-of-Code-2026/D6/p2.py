from collections import defaultdict, deque
import time

with open("./input.txt", "r") as f:
    data = [x.strip().split("-") for x in f.readlines()]

known = {
    '1': [47, 30],
    '2': [29, 59],
    '3':[56, 35],
}

target = '2026'
center = '1562' # from part 1

adj = defaultdict(list)
for d in data:
    x, ys = d[0], d[1].split(",")
    for y in ys:
        adj[x].append(y)
        adj[y].append(x)

count = {k: len(adj[k]) for k in adj.keys()}
corners = sorted(count.items(), key=lambda k: k[1])[:4]
corners = [x[0] for x in corners]

def manhatan_dist( c1, c2):
    return abs(int(c1[0]) - int(c2[0])) + abs(int(c1[1]) - int(c2[1]))

def is_ans(x, y, dist):
    for k in known.keys():
        if manhatan_dist((x, y), known.get(k)) != dist[k]:
            return False
    return True

def find_targets(x, targets, dist): # finds the given target nodes relative to the start point (x) given
    remaining = set(targets)
    if x in remaining:
        dist[x] = 0
        remaining.discard(x)
        if not remaining:
            return True
    visited = {x}
    q = deque([(x, 0)])
    while q:
        node, d = q.popleft()
        for y in adj[node]:
            if y in visited:
                continue
            visited.add(y)
            if y in remaining:
                dist[y] = d + 1
                remaining.discard(y)
                if not remaining:
                    return True
            q.append((y, d + 1))
    return False

start = time.time()

candidate_corners = defaultdict(list)
candidate_center = []

def find_candidates(c): # as manhatan dist can be same of a whole diagonal (2D plane), we have to figure out a way to first get a cord that fixes the positioning of the grid i.e. center (took the most time to get this)
    candidates = []
    dist = defaultdict(int)
    find_targets(c, known.keys(), dist)

    max_x = dist['1'] + known['1'][0]
    max_y = dist['1'] + known['1'][1]

    for x in range(max_x+ 1):
        for y in range(max_y+1):
            if is_ans(x, y, dist):
                candidates.append((x, y))

    return candidates if len(candidates) > 1 else candidates[0]

for c in corners:
    candidate_corners[c] = find_candidates(c)

candidate_center = find_candidates(center) # find the candidates for 4 corners

cent_to_cor = defaultdict(int)
find_targets(center, corners, cent_to_cor) # get the distance from center to each corners

for cent in candidate_center: # pick the center based on it's distance from 4 corners, turns out it's 40 form each corner
    is_center = [False for _ in range(4)] # 4 corners 
    for i, k in enumerate(corners):
        for cor in candidate_corners[k]:
            if manhatan_dist(cent, cor) == cent_to_cor[k]:
                is_center[i] = True
                break
    if all(is_center):
        known[center] = list(cent)
        break

# print(known)
t_x, t_y = find_candidates(target) # target is '2026' initialized above, only 1 candidate as we have a center fixed already
print(f'part 2: {t_x},{t_y}')

end = time.time()
print(f"{(end - start) * 1000:.2f} ms")