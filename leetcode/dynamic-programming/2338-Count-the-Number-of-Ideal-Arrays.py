class Solution:
    def idealArrays(self, n: int, maxValue: int) -> int:
        MOD = 10**9 + 7
        @cache
        def rec(k, val):
            if k == n:
                return comb(n - 1, k - 1)
            count = comb(n - 1, k - 1)
            
            for i in range(2, maxValue // val + 1):
                count = (count + rec(k + 1, val * i)) % MOD
            return count
        res = 0
        for i in range(1, maxValue + 1):
            res = (res + rec(1, i)) % MOD
        return res