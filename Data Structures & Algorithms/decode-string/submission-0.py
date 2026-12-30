class Solution:
    def decodeString(self, s: str) -> str:
        stack = [] # string & number to repeat 
        currString = ""
        currRepeat = 0

        for c in s:
            # if number, build number with * 10 prev & add new 
            if c.isdigit():
                currRepeat = (currRepeat * 10) + int(c)

            # if [ open, then keep track in stack & reset vars
            elif c == "[":
                stack.append([currString, currRepeat])
                currString = ""
                currRepeat = 0

            # ] close then pop from stack & update currString
            elif c == "]":
                prevString, prevRepeat = stack.pop()
                # update
                currString = prevString + (prevRepeat * currString)

            # if just char, just string concat
            else:
                currString += c
        
        return currString

        