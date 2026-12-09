class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        inc, dec = 1, 1
        lon = 1

        for i in range(1, len(nums)):
            if nums[i - 1] < nums[i]:
                inc += 1
                lon = max(lon, inc)
                dec = 1
            elif nums[i - 1] > nums[i]:
                dec += 1
                lon = max(lon, dec)
                inc = 1
            else:
                inc, dec = 1, 1
                lon = max(lon, inc)
                lon = max(lon, dec)
        return lon
