class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = nums[0]
        msum = nums[0]
        for n in nums[1:]:
            if cur < 0:
                cur = 0
            cur += n
            msum = max(msum, cur)
        return msum