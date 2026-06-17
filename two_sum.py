# Time Complexity: O(n)
# Space Complexity: O(n)

def twoSum(nums, target):
    mp = {}

    for i in range(len(nums)):
        complement = target - nums[i]

        if complement in mp:
            return [mp[complement], i]

        mp[nums[i]] = i