class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        stk = []

        for i in range(len(heights)):
            h = heights[i]
            while stk and heights[stk[-1]] <= h:
                stk.pop()
            stk.append(i) # 4
        return stk    
        
        '''
        mxh = 0
        for i in range(len(heights) - 1, -1, -1):
            h = heights[i]
            if h > mxh:
                stk.append(i)
                mxh = h
        
        res = []

        while stk:
            res.append(stk.pop())

        return res
        '''