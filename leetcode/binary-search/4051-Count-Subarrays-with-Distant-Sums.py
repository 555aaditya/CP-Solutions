class Solution:
    def distantSubarrays(self, nums: list[int], goal: int, k: int) -> int:
        n = len(nums)
        total = n * (n + 1) // 2

        lo = goal - k + 1
        hi = goal + k - 1
        if lo > hi:
            return total

        prefix = [0] * (n + 1)
        for i, v in enumerate(nums):
            prefix[i + 1] = prefix[i] + v

        sorted_p = sorted(set(prefix))
        m = len(sorted_p)
        tree = [0] * (m + 1)

        def add(i):
            i += 1
            while i <= m:
                tree[i] += 1
                i += i & -i

        def query(i):
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & -i
            return s

        near = 0
        for b in range(n + 1):
            if b > 0:
                left = bisect_left(sorted_p, prefix[b] - hi)
                right = bisect_right(sorted_p, prefix[b] - lo)
                near += query(right) - query(left)
            add(bisect_left(sorted_p, prefix[b]))

        return total - near