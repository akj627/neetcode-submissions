class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cnt = 1
        curr = nums[0]

        for i in range(1, len(nums)):
            if cnt == 0:
                curr = nums[i]
            if nums[i] == curr:
                cnt += 1
            else:
                cnt -= 1

        return curr
