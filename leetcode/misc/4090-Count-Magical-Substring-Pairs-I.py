class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)

        distinct = [[0] * n for _ in range(n)]

        for i in range(n):
            mask = 0
            count = 0

            for j in range(i, n):
                bit = 1 << (ord(s[j]) - ord('a'))

                if not (mask & bit):
                    mask |= bit
                    count += 1

                distinct[i][j] = count

        ans = 0

        for j in range(n - 1):
            left_count = [0] * 27

            for i in range(j, -1, -1):
                left_count[distinct[i][j]] += 1

            for k in range(j + 1, n):
                ans += left_count[distinct[j + 1][k]]

        return ans