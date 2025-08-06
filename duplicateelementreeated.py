def findDuplicates(nums):
    res = []
    for num in nums:
        index = abs(num) - 1
        if nums[index] < 0:
            res.append(abs(num))
        else:
            nums[index] *= -1
    return res

print(findDuplicates([4,3,2,7,8,2,3,1]))  
