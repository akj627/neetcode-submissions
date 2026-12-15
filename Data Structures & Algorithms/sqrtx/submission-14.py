class Solution:
    def mySqrt(self, x: int) -> int:
        
        l, r = 0, x
#0, 6
        while l <= r:
            mid = l + (r - l)//2
            #3
            if mid * mid == x:
                return mid

            if mid * mid > x:
                r = mid - 1# 3
            else:
                l = mid + 1#4

            #mid = 

        return r