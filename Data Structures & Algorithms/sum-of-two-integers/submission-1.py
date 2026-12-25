class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 100 + 111 =  1011
        mask = 0xFFFFFFFF

        while True:
            xr = (a ^ b) & mask
            carry = ((a & b) << 1) & mask
            if carry == 0:
                return xr if xr <= 0x7FFFFFFF else ~(xr ^ mask)
            a = xr
            b = carry