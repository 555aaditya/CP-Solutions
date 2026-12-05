class Solution:
    def setZeroes(self, a: List[List[int]]) -> None:
        r, c, rowZero = len(a), len(a[0]), 1

        for i in range(r):
            for j in range(c):
                if a[i][j] == 0:
                    a[0][j] = 0
                    if i > 0:
                        a[i][0] = 0
                    else:
                        rowZero = 0

        for i in range(1,r):
            for j in range(1,c):
                if a[0][j] == 0 or a[i][0] == 0:
                    a[i][j] = 0

        if a[0][0] == 0:
            for i in range(r):
                a[i][0] = 0

        if rowZero == 0:
            for j in range(c):
                a[0][j] = 0