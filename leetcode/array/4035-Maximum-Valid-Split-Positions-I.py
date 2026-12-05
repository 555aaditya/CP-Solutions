class Solution:
    def maxValidSplits(self, nums: List[int]) -> int:
        def score(arr):
            m = len(arr)
            if m < 2:
                return 0
            G = 0
            for v in arr:
                G = gcd(G, v)
            g, a = 0, 0
            for i, v in enumerate(arr):
                g = gcd(g, v)
                if g == G:
                    a = i
                    break
            g, b = 0, 0
            for i in range(m - 1, -1, -1):
                g = gcd(g, arr[i])
                if g == G:
                    b = i
                    break
            return max(0, b - a)

        best = score(nums)
        for j in range(len(nums)):
            best = max(best, score(nums[:j] + nums[j + 1:]))
        return best