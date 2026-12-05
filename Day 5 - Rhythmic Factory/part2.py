with open('input.txt','r') as f:
    reachable = set()
    reachable.add(0)
    buttons=[]
    for b in f.read().split(" "):
        buttons.append(b)
    for _ in range(20):
        new=set()
        for i in reachable:
            for b in buttons:
                if '*' in b:
                    num=int(b[-2])
                    res=num*i
                elif '/' in b:
                    num=int(b[-2])
                    if i==0:
                        continue
                    else:
                        res=i//num
                elif '->' in b:
                    num1=int(b[1])
                    num2=int(b[-2])
                    res=int(str(i).replace(str(num1), str(num2)))
                elif 'oct' in b:
                    res=int(oct(i)[2:])
                elif 'bksp' in b:
                    res=int(str(i)[:-1] or '0')
                else:
                    val=b[1]
                    if i==0:
                        res=int(val)
                    else:
                        res=int(str(i)+val)
                if len(str(res))>4:
                    continue
                else:
                    new.add(res)
        reachable.update(new)
    print(sum(reachable))
        