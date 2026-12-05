class Solution:
    def moveZeroes(self, arr: List[int]) -> None:
        # last non-zero index
        j = 0

        for i in range(len(arr)):
            if(arr[i] != 0):
                arr[j], arr[i] = arr[i], arr[j]
                j+=1
        