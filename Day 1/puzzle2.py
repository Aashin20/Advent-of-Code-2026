from collections import defaultdict
import heapq

nums = defaultdict(int)
with open("input1.txt") as n:
    for line in n:
        nums[int(line)]+=1
num = heapq.nsmallest(3,nums,key=nums.get)
ans = 1
for i in num:
    ans*=i
print(ans)
