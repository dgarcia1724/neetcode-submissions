class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for op in operations:
            if op == "+":
                stack.append(stack[-1] + stack[-2])
            elif op == "D":
                newScore = stack[-1] * 2
                stack.append(newScore)
            elif op == "C":
                stack.pop()
            else:
                score = int(op)
                stack.append(score)
        
        return sum(stack)
        