class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ds = {}

        for c in s:
            ds[c] = ds.get(c, 0) + 1

        for c in t:
            if c not in ds.keys() or ds[c] == 0:
                return False

            ds[c] = ds[c] - 1
        # r = 0, a = 0, c = 0, e = 0
        return True