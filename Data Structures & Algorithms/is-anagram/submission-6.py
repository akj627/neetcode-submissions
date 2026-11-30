class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ds = [0] * 26

        for c in s:
            ai = ord(c) - ord('a')
            ds[ai] += 1

        for c in t:
            ai = ord(c) - ord('a')
            if ds[ai] == 0:
                return False

            ds[ai] -= 1
        # r = 0, a = 0, c = 0, e = 0
        return True