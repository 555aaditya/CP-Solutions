class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        i = 0

        for op in operations:
            if op[1] == "-":
                i -= 1
            elif op[1] == "+":
                i += 1
        
        return i