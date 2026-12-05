class Solution:
    def kthDigit(self, k: int) -> int:

        def du(x):
            if x<=0:
                return 0

            total = 0
            start = 1
            length = 1

            while start <= x:
                end = min(x, start*10-1)
                total += (end - start + 1)*length
                start *= 10
                length += 1

            return total 

        low , high = 0, 1

        while du(10*high+9)<k:
            high*=2

        while low < high:
            mid = (low+high)//2

            if du(10*mid+9)>=k:
                high = mid
            else:
                low = mid+1
        b = low

        if b == 0:
            before = 0
            numbers = list(range(1,10))
        else:
            before = du(10*b-1)
            numbers = list(range(10*b,10*b+10))

        offset = k - before - 1

        if b%2 == 1:
            numbers.reverse()

        for num in numbers:
            length = len(str(num))

            if offset < length:
                return int(str(num)[offset])
            offset -= length 
        return -1