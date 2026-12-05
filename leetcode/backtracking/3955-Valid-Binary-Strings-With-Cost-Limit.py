class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        ans = []
        def dfs(i, prev_one, cost, path):
            if cost > k:
                return
            if i == n:
                ans.append("".join(path))
                return
            path.append('0')
            dfs(i + 1, False, cost, path)
            path.pop()
            if not prev_one and cost + i <= k:
                path.append('1')
                dfs(i + 1, True, cost + i, path)
                path.pop()
        dfs(0, False, 0, [])
        return ans