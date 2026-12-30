class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        currString = ""
        repeat = 0

        for c in s:
            # digit
            if c.isdigit():
                repeat = (repeat * 10) + int(c)
            elif c == "[":
                stack.append((currString, repeat))
                currString = ""
                repeat = 0
            elif c == "]":
                prevString, prevRepeat = stack.pop()
                currString = prevString + (prevRepeat * currString)
            else:
                currString += c
        
        return currString