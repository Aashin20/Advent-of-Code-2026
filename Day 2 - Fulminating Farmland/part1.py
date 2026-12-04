waypoints = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}

with open("input.txt",'r') as n:
    cur = "r"
    ans=0
    for i in n.read():
        if waypoints[cur]==waypoints[i]:
            ans+=6
        elif waypoints[cur]>waypoints[i]:
            ans+=6-(waypoints[cur]-waypoints[i])
        else:
            ans+=waypoints[i]-waypoints[cur]
        cur=i
    print(ans)