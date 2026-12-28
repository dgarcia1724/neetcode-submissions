class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]: 
        stack = []

        for a in asteroids:
            while stack and stack[-1] > 0 and a < 0:
                # a is greater abs(), then pop from stack
                if abs(a) > stack[-1]:
                    stack.pop()

                # a is smaller, then a disappears
                elif abs(a) < stack[-1]:
                    a = 0
                    break
                else:
                # same, then pop & a disappears
                    stack.pop()
                    a = 0
                    break
            if a:
                stack.append(a)
        
        return stack

        