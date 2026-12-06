class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dnums = {}

        for i in range(len(nums)):
            if nums[i] in dnums.keys():
                return [dnums[nums[i]], i]
        
            dnums[target - nums[i]] = i