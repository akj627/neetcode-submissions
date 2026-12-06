class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0

        for n in nums:
            res = res ^ n
        # 11 ^ 10 = 01 ^ 11 = 10
        return res