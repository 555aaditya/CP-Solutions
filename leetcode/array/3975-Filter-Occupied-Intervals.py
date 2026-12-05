class Solution:
    def filterOccupiedIntervals(self, a: List[List[int]], b: int, c: int) -> List[List[int]]:
        if not a:
            return []
        
        a.sort()
        m = []

        for l,r in a:
            if not m or l > m[-1][1]+1:
                m.append([l,r])
            else:
                m[-1][1] = max(m[-1][1],r)

        ans = []

        for l,r in m:
            if r<b or l>c:
                ans.append([l,r])
            else:
                if l<b:
                    ans.append([l,b-1])
                if r>c:
                    ans.append([c+1,r])

        return ans