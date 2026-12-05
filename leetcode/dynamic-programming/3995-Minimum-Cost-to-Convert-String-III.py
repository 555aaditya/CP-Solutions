class Solution:
    def minCost(self, source: str, target: str, rules: list[list[str]], costs: list[int]) -> int:
        INF = float('inf')

        n = len(source)
        if len(target) != n:
            return -1

        rule_info = []
        for (pat,rep),cost in zip(rules,costs):
            c = cost + pat.count('*')
            rule_info.append((pat,rep,c,len(pat)))

        dp = [INF]*(n+1)
        dp[0] = 0

        for l in range(1,n+1):
            if dp[l-1]<INF and source[l-1]==target[l-1]:
                dp[l] = dp[l-1]

            for pat, rep, c, ln in rule_info:
                if l<ln:
                    continue
                start = l-ln
                if dp[start] == INF:
                    continue
                match = True 

                for j in range(ln):
                    pc = pat[j]
                    if pc != '*' and pc != source[start+j]:
                        match = False
                        break
                if match and rep == target[start:l]:
                    cand = dp[start]+c
                    if cand < dp[l]:
                        dp[l]=cand

        return dp[n] if dp[n] < INF else -1