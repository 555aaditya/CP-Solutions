class Solution:
    def sortArrayByParityII(self, arr: List[int]) -> List[int]:
        n = len(arr)
        i,j=0,1

        while i<n and j<n:
            if arr[i]%2==0:
                i+=2 

            if arr[j]%2!=0:
                j+=2

            else:
                arr[i],arr[j]=arr[j],arr[i]
        
        return arr