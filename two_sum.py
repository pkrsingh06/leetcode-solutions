def twoSum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        resDiff = target - num
        if resDiff in seen:
            return [seen[resDiff],i]
        seen[num] = i

nums = [2, 11, 12,7, 15]
target = 14
print("Answer:",twoSum(nums, target))