with open("input.txt",'r') as f:
    ans=0
    for line in f:
        line=line.strip()
        for k in range(1,len(line)+1):
                j=0
                valid = True
                print(k,line)
                d={}
                while j!=len(line):
                    pos=j%k
                    if line[j]=='?':
                        j+=1
                        continue
                    if pos not in d:
                        d[pos]=line[j]
                    elif d[pos]!=line[j]:
                        valid = False
                        break 
                    j+=1
                if valid:
                    ans+=k
                    break
    print(ans)
