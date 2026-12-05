class Solution:
    def transformArray(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            if arr[i]%2==0:
                arr[i] = 0
            else: 
                arr[i] = 1
        return(sorted(arr))