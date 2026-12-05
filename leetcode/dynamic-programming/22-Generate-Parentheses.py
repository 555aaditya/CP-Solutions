class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        dp = {0: [""]}

        for i in range(1, n + 1):

            cur = []

            for j in range(i):

                for left in dp[j]:

                    for right in dp[i - 1 - j]:

                        cur.append("(" + left + ")" + right)

            dp[i] = cur

        return dp[n]