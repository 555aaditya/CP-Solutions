from collections import defaultdict
import heapq

class Solution:
    def find(self, limit, adj, online, k):
        dist = [float('inf')] * self.n
        dist[0] = 0

        pq = [(0, 0)]

        while pq:
            currCost, node = heapq.heappop(pq)

            if currCost > dist[node]:
                continue

            for nxtNode, cst in adj[node]:
                if cst < limit:
                    continue

                if nxtNode != self.n - 1 and not online[nxtNode]:
                    continue

                newCost = currCost + cst

                if newCost < dist[nxtNode]:
                    dist[nxtNode] = newCost
                    heapq.heappush(pq, (newCost, nxtNode))

        return dist[self.n - 1] <= k

    def findMaxPathScore(self, edges, online, k):
        self.n = len(online)
        adj = defaultdict(list)

        low = float('inf')
        high = 0

        for u, v, cst in edges:
            adj[u].append((v, cst))
            low = min(low, cst)
            high = max(high, cst)

        res = -1

        while low <= high:
            mid = low + (high - low) // 2

            if self.find(mid, adj, online, k):
                res = mid
                low = mid + 1
            else:
                high = mid - 1

        return res