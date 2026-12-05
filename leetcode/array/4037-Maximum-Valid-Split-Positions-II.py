class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0] * n
        g = 0
        for i, v in enumerate(nums):
            g = gcd(g, v)
            pre[i] = g
        suf = [0] * n
        g = 0
        for i in range(n - 1, -1, -1):
            g = gcd(g, nums[i])
            suf[i] = g
        G = pre[-1]

        def score(arr):
            m = len(arr)
            if m < 2:
                return 0
            tot = 0
            for v in arr:
                tot = gcd(tot, v)
            g, a = 0, 0
            for i, v in enumerate(arr):
                g = gcd(g, v)
                if g == tot:
                    a = i
                    break
            g, b = 0, 0
            for i in range(m - 1, -1, -1):
                g = gcd(g, arr[i])
                if g == tot:
                    b = i
                    break
            return max(0, b - a)

        best = score(nums)
        for j in range(n):
            left = pre[j - 1] if j else 0
            right = suf[j + 1] if j + 1 < n else 0
            if gcd(left, right) != G:
                best = max(best, score(nums[:j] + nums[j + 1:]))
        return best