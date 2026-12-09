class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        while l <= r:
            mid = l + (r - l)//2
            sq = mid * mid
            if sq == x:
                return mid
            if sq < x:
                l = mid + 1
            else:
                r = mid - 1

        return r
        '''
        n = 0

        while True:
            n2 = n * n
            if n2 == x:
                return n
            if n2 > x:
                return n - 1
            n += 1
            '''