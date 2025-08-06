def canBeEqual(target, arr):
    return sorted(target) == sorted(arr)

print(canBeEqual([1,2,3,4], [2,4,1,3])) 
