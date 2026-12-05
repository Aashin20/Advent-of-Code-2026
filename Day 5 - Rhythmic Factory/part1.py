with open('input.txt','r') as f:
    reachable = set()
    reachable.add(0)
    buttons=[]
    for b in f.read().split(" "):
        buttons.append(b)
    for _ in range(3):
        new=set()
        for i in reachable:
            for b in buttons:
                if '*' in b:
                    num=int(b[-2])
                    new.add(num*i)
                elif '/' in b:
                    num=int(b[-2])
                    if i==0:
                        continue
                    else:
                        new.add(i//num)
                elif '->' in b:
                    num1=int(b[1])
                    num2=int(b[-2])
                    new.add(int(str(i).replace(str(num1), str(num2))))
                elif 'oct' in b:
                    new.add(int(oct(i)[2:]))
                elif 'bksp' in b:
                    new.add(int(str(i)[:-1] or '0'))
                else:
                    val=b[1]
                    if i==0:
                        new.add(int(val))
                    else:
                        new.add(int(str(i)+val))
        reachable.update(new)
    print(sum(reachable))
        