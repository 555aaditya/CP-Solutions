class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        ans = 0
        l = max(1, n-k)
        r = n+k

        for i in range(l, r+1):
            if (n&i) == 0:
                    ans += i

        return ans