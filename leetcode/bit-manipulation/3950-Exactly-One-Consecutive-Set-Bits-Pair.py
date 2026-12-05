class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        cnt = 0 

        while n>1:
            if (n&1) and ((n>>1)&1):
                cnt += 1
            n >>= 1
        return cnt == 1