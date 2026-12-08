with open('test.txt','r') as f:
    for line in f:
        line=line.strip().split(" ")
        if "Seed:" in line:
            seed=line[-1]
        if "start:" in line:
            start=int(line[-1])
        if "length:" in line:
            length=int(line[-1])
target=start+length
for i in range(target):
    new=seed[i:i+i+1]
    seed=seed+new[::-1]
print(seed[start-1:start+length-1])