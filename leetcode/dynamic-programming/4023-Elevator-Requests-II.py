class Solution:
    def elevatorRequests(self, n: int, start: int, requests: List[int]) -> int:
        req = [x for x in requests if x != start]
        points = sorted(req + [start])
        m = len(req)
        sz = len(points)

        weight = [0 if x == start else 1 for x in points]

        pref = [0] * (sz + 1)
        for i in range(sz):
            pref[i + 1] = pref[i] + weight[i]

        def count(l, r):
            return pref[r + 1] - pref[l]

        INF = 10**30

        dpL = [[INF] * sz for _ in range(sz)]
        dpR = [[INF] * sz for _ in range(sz)]

        start_idx = points.index(start)

        dpL[start_idx][start_idx] = 0
        dpR[start_idx][start_idx] = 0

        for length in range(1, sz + 1):
            for l in range(sz - length + 1):
                r = l + length - 1

                if not (l <= start_idx <= r):
                    continue

                remaining = m - count(l, r)

                if dpL[l][r] < INF:
                    if l > 0:
                        d = points[l] - points[l - 1]
                        dpL[l - 1][r] = min(
                            dpL[l - 1][r],
                            dpL[l][r] + d * remaining
                        )

                    if r < sz - 1:
                        d = points[r + 1] - points[l]
                        dpR[l][r + 1] = min(
                            dpR[l][r + 1],
                            dpL[l][r] + d * remaining
                        )

                if dpR[l][r] < INF:
                    if l > 0:
                        d = points[r] - points[l - 1]
                        dpL[l - 1][r] = min(
                            dpL[l - 1][r],
                            dpR[l][r] + d * remaining
                        )

                    if r < sz - 1:
                        d = points[r + 1] - points[r]
                        dpR[l][r + 1] = min(
                            dpR[l][r + 1],
                            dpR[l][r] + d * remaining
                        )

        return min(dpL[0][sz - 1], dpR[0][sz - 1])