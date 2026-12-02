class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        result.append(self.outer(matrix))
        middle = [row[1:-1] for row in matrix[1:-1]]
        print(middle)
        while middle and middle[0]:
            result.append(self.outer(middle))
            middle = [row[1:-1] for row in middle[1:-1]]
        flat = [item for sublist in result for item in sublist]
        return flat
            
    
    def outer(self, matrix: List[List[int]]) -> List[int]:
        rows = len(matrix)
        cols = len(matrix[0])
        print(cols)
        print(rows)
        result = []
        for c in range(cols - 1):
            result.append(matrix[0][c])

        for r in range(rows):
            result.append(matrix[r][cols - 1])
        if rows > 1:
            for c in range(cols - 2, -1, -1):
                result.append(matrix[rows - 1][c])

        if cols > 1:
            for r in range(rows - 2, 0, -1):
                result.append(matrix[r][0])
        return result