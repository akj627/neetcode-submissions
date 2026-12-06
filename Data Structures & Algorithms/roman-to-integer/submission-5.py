class Solution:
    def romanToInt(self, s: str) -> int:
        drom = {
            'I' : 1,
            'V' : 5,
            'X' : 10,
            'L' : 50,
            'C' : 100,
            'D' : 500,
            'M' : 1000
        }

        res = drom.get(s[0], 0)

        for i in range(1, len(s)):
            # I = 1, X = 11
            prev = s[i - 1]
            curr = s[i]
            if ((s[i - 1] == 'I' and (s[i] == 'V' or s[i] == 'X'))
                or (s[i - 1] == 'X' and (s[i] == 'L' or s[i] == 'C'))
                or (s[i - 1] == 'C' and (s[i] == 'D' or s[i] == 'M'))):
                res = res - 2 * drom.get(s[i - 1], 0) + drom.get(s[i], 0)
                continue

            res += drom.get(s[i], 0)

        return res