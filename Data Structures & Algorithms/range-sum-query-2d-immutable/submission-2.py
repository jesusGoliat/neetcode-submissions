class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        self.prefix = [[0]*(len(matrix[0])+1) for _ in range(len(matrix)+1)]
        for i in range(1,len(self.prefix)):
            prefix_row = 0
            for j in range(1,len(self.prefix[0])):
                self.prefix[i][j] = prefix_row + self.prefix[i-1][j] + matrix[i-1][j-1]
                prefix_row += matrix[i-1][j-1]



    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        upper_sum = self.prefix[row1][col2+1] - self.prefix[row1][col1]
        left_sum = self.prefix[row2+1][col1]
        return self.prefix[row2+1][col2+1] - upper_sum - left_sum