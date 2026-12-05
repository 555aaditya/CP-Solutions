class Solution:
    def minDays(self, n: int) -> int:
        if n == 0:
            return 0

        tri = []
        k = 1
        while k * (k + 1) // 2 <= n:
            tri.append((k, k * (k + 1) // 2))
            k += 1

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        for k, t in tri:
            w = k + 1
            for s in range(t, n + 1):
                prev = dp[s - t] + w
                if prev < dp[s]:
                    dp[s] = prev

        return dp[n] - 1