loc={}
def find_coord(val):
    with open("input.txt",'r') as f:
        for line in f:
            line=line.strip().split(" ")
            if line[0]==val:
                if "at" in line:
                    x,y=line[-1].split(",")
                    loc[val]=[int(x),int(y)]
                    return loc[val]
                elif "from" in line:
                    if line[-1] in loc:
                        i,j=loc[line[-1]]
                    else:
                        i,j=find_coord(line[-1])
                    x,y=line[2].split(",")
                    x = i + int(x)
                    y = j + int(y)
                    loc[val]=[x,y]
                    return loc[val]
                elif "between" in line:
                    a=line[-1]
                    b=line[-3]
                    if a not in loc:
                        a=find_coord(a)
                    else:
                        a=loc[a]
                    if b not in loc:
                        b=find_coord(b)
                    else:
                        b=loc[b]
                    loc[val]=[(a[0]+b[0])//2,(a[1]+b[1])//2]
                    return loc[val]


with open("input.txt",'r') as f:
    for line in f:
        line=line.strip().split(" ")
        if "SHOVEL" in line:
            a=line[-1]
            b=line[-3]
            a_coord=find_coord(a)
            b_coord=find_coord(b)
            break
    print(int((a_coord[0]+b_coord[0])//2),int((a_coord[1]+b_coord[1])/2))