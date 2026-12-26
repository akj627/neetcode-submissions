class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = set()
        cols = set()
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)

        for i in range(len(matrix)):
            if i in rows:                    
                for j in range(len(matrix[i])):
                    matrix[i][j] = 0

        for j in range(len(matrix[0])):
            if j in cols:                    
                for i in range(len(matrix)):
                    matrix[i][j] = 0