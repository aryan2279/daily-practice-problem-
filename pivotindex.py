def pivotIndex(nums):
    total = sum(nums)
    left = 0
    for i, num in enumerate(nums):
        if left == (total - left - num):
            return i
        left += num
    return -1

print(pivotIndex([1,7,3,6,5,6]))