class Solution:
    def search(self, arr: List[int], target: int) -> int:
        def binarySearch(arr: list[int], target: int, low: int, high: int) -> int:
            if low > high:
                return -1

            mid = (low+high)//2

            if arr[mid] == target:
                return mid

            elif arr[mid] < target:
                return binarySearch(arr, target, mid+1, high)

            else:
                return binarySearch(arr, target, low, mid-1)

        low, high = 0, len(arr)-1
        return binarySearch(arr, target, low, high)