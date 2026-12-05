class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        pos = defaultdict(list)
        for i,v in enumerate(nums):
            pos[v].append(i)

        count = 0
        for idx in pos.values():
            if len(idx)==3 and idx[1] - idx[0] == idx[2] - idx[1]:
                count += 1
        return count