class Solution:
    def numIdenticalPairs(self, arr: List[int]) -> int:
        count = 0
        n = len(arr)

        for i in range(n):
            for j in range(1,n):
                if (arr[i] == arr[j]) and i<j:
                    count += 1
        return count