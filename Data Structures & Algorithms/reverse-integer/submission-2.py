class Solution:
    def reverse(self, x: int) -> int:
        revx = 0
        isneg = False
        if x < 0:
            isneg = True
            x = -x

        while x > 0:
            revx = revx * 10 + (x % 10)
            x = x // 10
            if isneg and revx > 2**31:
                return 0
            if not isneg and revx > 2**31 - 1:
                return 0
    
        if isneg:
            revx = -revx

        return revx