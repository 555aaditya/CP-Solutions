class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        crnt = 0
        time = 0

        for floor in requests:
            time += abs(crnt - floor)
            crnt = floor
        return time