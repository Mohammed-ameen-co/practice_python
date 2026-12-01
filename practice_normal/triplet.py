nums = [-1, 0, 1, 2, -1, -4]

result = []

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        for k in range(j+1,len(nums)):
            if nums[i] + nums[j] + nums[k] == 0:
                triplet = sorted([nums[i],nums[j],nums[k]])

                if triplet not in result:
                    result.append(triplet)
print(result)


