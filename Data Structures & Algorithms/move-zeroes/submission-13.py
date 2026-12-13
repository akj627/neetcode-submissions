class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0

        while l < len(nums) and nums[l] != 0:
            l += 1

        for r in range(l + 1, len(nums)):
            if nums[r] != 0:
                nums[l] = nums[r]
                nums[r] = 0
                l += 1
                # 0 0 1 2 0 5
                # 1 0 1 2 0 5
                # 1 2 1 2 0 5
                # 1 2 2 2 0 5 