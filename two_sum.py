def twoSum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        resDiff = target - num
        if resDiff in seen:
            return [seen[resDiff],i]
        seen[num] = i

nums = [2, 7, 11, 15]
target = 9
print("Answer:",twoSum(nums, target))