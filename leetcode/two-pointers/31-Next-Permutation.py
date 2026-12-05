class Solution:
    def nextPermutation(self, arr: List[int]) -> None:
        pivot = -1

        for i in range(len(arr)-2,-1,-1):
            if arr[i] < arr[i+1]:
                pivot = i
                break
            
        if pivot == -1:
            arr.reverse()
            return

        for j in range(len(arr)-1,pivot,-1):
            if arr[j] > arr[pivot]:
                arr[j], arr[pivot] = arr[pivot], arr[j]
                break
            
        arr[pivot+1:] = arr[pivot+1:][::-1]
        