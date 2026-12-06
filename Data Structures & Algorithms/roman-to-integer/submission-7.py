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
            if ((prev == 'I' and (curr == 'V' or curr == 'X'))
                or (prev == 'X' and (curr == 'L' or curr == 'C'))
                or (prev == 'C' and (curr == 'D' or curr == 'M'))):
                res = res - 2 * drom.get(prev, 0) + drom.get(curr, 0)
                continue

            res += drom.get(curr, 0)

        return res