nums = [2,7,11,15]
target = 9
seen = {}
for i, num in enumerate(nums):
    complement = target-num
    if complement in seen:
       seen[complement] = [seen[complement], i]
       print(seen)
    print(i)
    seen[num]=i

print(seen)


