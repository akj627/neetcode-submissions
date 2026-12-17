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
    
        if isneg:
            revx = -revx

        if -2**31 > revx or revx > 2**31 - 1:
            return 0 

        return revx