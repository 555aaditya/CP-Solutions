class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        q = deque()
        visited = set()
        q.append(start)

        while q:
            indx = q.popleft()
            if arr[indx]==0:
                return True

            for i in ((indx+arr[indx]),(indx-arr[indx])):
                if 0<=i<len(arr) and i not in visited:
                    q.append(i)
                    visited.add(i)
        return False