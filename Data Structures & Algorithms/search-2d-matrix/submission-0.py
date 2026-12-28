class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix) - 1
        col = len(matrix[0]) - 1
        left = 0
        while left < row:
            middle = (left+row) // 2
            val = matrix[middle][col]
            if val == target:
                return True
            elif target > val:
                left = middle + 1
            else:
                row = middle
        left = 0
        while left <= col:
            middle = (left+col) // 2
            val = matrix[row][middle]
            if val == target:
                return True
            elif target > val:
                left = middle + 1
            else:
                col = middle - 1
        return False         