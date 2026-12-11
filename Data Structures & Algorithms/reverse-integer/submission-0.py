class Solution:
    def reverse(self, x: int) -> int:
        isneg = x < 0

        x = abs(x)

        revx = 0
        while x != 0:
            revx = revx * 10 + (x % 10)
            x = x // 10

        if revx > 2**31 - 1:
            return 0
        return revx * -1 if isneg else revx