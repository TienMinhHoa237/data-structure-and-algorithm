class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}
        for i in range (len(nums)):
            k = target - nums[i]
            if k in d:
                return [d[k], i]
            d[nums[i]] = i        