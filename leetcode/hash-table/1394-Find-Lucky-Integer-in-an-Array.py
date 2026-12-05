class Solution:
    def findLucky(self, arr: List[int]) -> int:
        arr.sort(reverse=True)
        _max = -1
        n = len(arr)
        i = 0

        while i < n:
            current = arr[i]
            count = 0
            while i < n and arr[i] == current:
                count += 1
                i += 1
            if count == current:
                _max = max(_max, current)
        
        return _max