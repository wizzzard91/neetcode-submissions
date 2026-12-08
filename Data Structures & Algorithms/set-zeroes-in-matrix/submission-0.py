class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """ We can use the topmost row and leftmost column of the matrix as boolean arrays by marking 0 instead of true. However, since they overlap at one cell, we use a single variable to track the top row separately. We then iterate through the matrix and mark zeros accordingly. 
        """

        has0inTopRow = False
        has0inLeftCol = False

        ROWS, COLS = len(matrix), len(matrix[0])

        # if there are 0 in left col
        for r in range(ROWS):
            if matrix[r][0] == 0:
                has0inLeftCol = True
                break

        for c in range(COLS):
            if matrix[0][c] == 0:
                has0inTopRow = True
                break

        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0

        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0

        if has0inTopRow:
            for c in range(COLS):
                matrix[0][c] = 0

        if has0inLeftCol:
            for r in range(ROWS):
                matrix[r][0] = 0
        














