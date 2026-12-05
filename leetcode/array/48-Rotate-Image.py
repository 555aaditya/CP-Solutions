class Solution:
    def rotate(self, a: List[List[int]]) -> None:
        n = len(a)

        for i in range(n):
            for j in range(i+1,n):
                a[i][j], a[j][i] = a[j][i], a[i][j]

        for i in range(n):
            l, r = 0, len(a)-1
            while l<r:
                a[i][l], a[i][r] = a[i][r], a[i][l]
                l += 1
                r -= 1

        