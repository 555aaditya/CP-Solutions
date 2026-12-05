class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        after_rows = [ [grid[i][(j + rowShift[i]) % n] for j in range(n)] for i in range(n) ] 
        return [ [after_rows[(i + colShift[j]) % n][j] for j in range(n)] for i in range(n) ]