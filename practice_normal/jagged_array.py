arr = [[1,2,3,4,5],[6,[7],8,9,10]]
arr2 = []

for i in arr:
    for j in i:

        if isinstance(j, list):
            arr2.extend(j)
        else:
            arr2.append(j)



print(arr2)