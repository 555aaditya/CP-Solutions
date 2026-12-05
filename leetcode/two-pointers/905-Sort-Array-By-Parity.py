class Solution:
    def sortArrayByParity(self, arr: List[int]) -> List[int]:
        n = len(arr)
        index = 0

        for i in range(n):
            if arr[i]%2==0:
                arr[i],arr[index]=arr[index],arr[i]
                index += 1
        return arr
                
                