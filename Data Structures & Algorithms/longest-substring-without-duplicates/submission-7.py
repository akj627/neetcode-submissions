class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        lo = 0
        lenth = 0

        for i, c in enumerate(s):
            while c in seen:
                seen.remove(s[lo])
                lo += 1
            seen.add(c)
            lenth = max (lenth, i - lo + 1)

        return lenth