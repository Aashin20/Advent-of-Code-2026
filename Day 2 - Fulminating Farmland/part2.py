from collections import defaultdict

waypoints = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
count=defaultdict()
ans=0

def calculate_distance(cur):
    maxx=-1
    keyy=""
    for i in count:
        if count[i]==0:
            continue
        ans=0
        if waypoints[cur]==waypoints[i]:
            ans+=6
        elif waypoints[cur]>waypoints[i]:
            ans+=6-(waypoints[cur]-waypoints[i])
        else:
            ans+=waypoints[i]-waypoints[cur]
        if ans>maxx: 
            maxx=ans
            keyy=i
    return [keyy,maxx]

with open('input.txt','r') as n:
    for i in n.read().strip():
        count[i]+=1
print(count)
cur="r"
while count:
    distance = calculate_distance(cur)
    print(count)
    print(distance)
    cur=distance[0]
    ans+=distance[1]
    count[distance[0]]-=1
    while count[distance[0]]!=0:
        ans+=6
        count[distance[0]]-=1
    del count[distance[0]]
print(count)
print(ans)