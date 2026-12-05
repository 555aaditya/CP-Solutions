class Solution:
    def shuffle(self, arr: List[int], n: int) -> List[int]:
        ans = []
        
        for i in range(n):
            ans.append(arr[i])
            ans.append(arr[i+n])

        return ans
