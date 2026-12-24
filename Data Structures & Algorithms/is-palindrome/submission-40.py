class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            # make sure each is valid
            while l < r and not self.isAlphaNum(s[l]):
                l += 1
            while l < r and not self.isAlphaNum(s[r]):
                r -= 1
            
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
        
            

    def isAlphaNum(self, char):
        if (
            ord("a") <= ord(char) <= ord("z") or
            ord("A") <= ord(char) <= ord("Z") or
            ord("0") <= ord(char) <= ord("9")
        ):
            return True
            
        