class Solution:
    def spiralOrder(self, a: List[List[int]]) -> List[int]:
        left, right, bottom, top = 0, len(a[0])-1, len(a)-1, 0
        result = []

        while top <= bottom and left <= right:
            for i in range(left, right+1):
                result.append(a[top][i])
            top += 1

            for i in range(top, bottom+1):
                result.append(a[i][right])
            right -= 1

            if bottom >= top:
                for i in range(right, left-1, -1):
                    result.append(a[bottom][i])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top-1, -1):
                    result.append(a[i][left])
                left += 1
            
        return result
