class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        if n == 1:
            return s

        high_cnt = n//2
        return s + m + (high_cnt - 1)*(m-1)