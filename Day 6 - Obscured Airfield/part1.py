from collections import defaultdict
from collections import deque

graph = defaultdict(set)

with open("input.txt", "r") as f:
    for line in f:
        node, nei = line.strip().split("-")
        node = int(node)
        nei = list(map(int, nei.split(",")))

        for i in nei:
            graph[node].add(i)
            graph[i].add(node)
corners=[]
print(graph)
for i in graph:
    if len(graph[i])==2:
        corners.append(i)
print(corners)
def bfs(i):
    dist={i:0}
    q=deque([i])
    while q:
        node=q.popleft()
        for nei in graph[node]:
            if nei not in dist:
                dist[nei]=dist[node]+1
                q.append(nei)
    return dist
dist={}
for corner in corners:
    dist[corner]=bfs(corner)
print(dist)
for node in graph:
    d = [dist[corner][node] for corner in corners]
    if len(set(d))==1:
        print(node)