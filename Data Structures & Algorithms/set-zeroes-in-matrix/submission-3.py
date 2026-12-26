class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        first_row_zero = False

        # 1. Mark: row 0 holds column markers, column 0 holds row markers
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    if i > 0:
                        matrix[i][0] = 0
                    else:
                        first_row_zero = True

        # 2. Zero inner cells by row (skip row 0 so its markers survive)
        for i in range(1, rows):
            if matrix[i][0] == 0:
                for j in range(1, cols):
                    matrix[i][j] = 0

        # 3. Zero by column, including column 0 via matrix[0][0]
        for j in range(cols):
            if matrix[0][j] == 0:
                for i in range(1, rows):
                    matrix[i][j] = 0

        # 4. Row 0 last, using the saved flag
        if first_row_zero:
            for j in range(cols):
                matrix[0][j] = 0