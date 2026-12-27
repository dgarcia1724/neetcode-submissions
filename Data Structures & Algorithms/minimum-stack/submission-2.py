# 155. Min Stack

# 1. Problem
# Design a stack that supports push, pop, top,
# and retrieving the minimum element in O(1) time.


# 2. Example
# Input:
# push(5)
# push(3)
# push(7)
# getMin()
# pop()
# pop()
# getMin()
#
# Output:
# None, None, None, 3, None, None, 5
#
# After removing 7 and 3, the minimum becomes 5.


# 3. Approach
#
# I would use two stacks:
# - stack: stores the actual values.
# - minStack: stores the minimum value at each level.
#
# ⭐ Whenever we push a new element, we compare it
# with the previous minimum and store the smaller value
# in minStack.
#
# ⭐ Whenever we pop an element, we also pop from
# minStack, automatically restoring the previous minimum.
#
# This allows us to retrieve the minimum in O(1) time
# without traversing the entire stack.
#
# Example:
#
# Operation     stack          minStack
# push(5)       [5]            [5]
# push(3)       [5, 3]         [5, 3]
# push(7)       [5, 3, 7]      [5, 3, 3]
# push(2)       [5, 3, 7, 2]   [5, 3, 3, 2]
# pop()         [5, 3, 7]      [5, 3, 3]
# pop()         [5, 3]         [5, 3]
# pop()         [5]            [5]


# 4. Implementation

class MinStack:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # ⭐ Compare the incoming value with the previous
        # minimum to determine the new minimum.
        if self.minStack:
            val = min(val, self.minStack[-1])

        self.minStack.append(val)

    def pop(self) -> None:

        # ⭐ Pop from both stacks to automatically
        # restore the previous minimum.
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:

        # The top of minStack always stores
        # the minimum of the current stack.
        return self.minStack[-1]


# 5. Time & Space Complexity
#
# Time complexity:
#
# push(): O(1) amortized
# - Append one element to stack: O(1) amortized.
# - Compare with the previous minimum: O(1).
# - Append the new minimum: O(1) amortized.
#
# pop(): O(1) amortized
# - Remove one element from each stack.
#
# top(): O(1)
# - Access the last element of stack.
#
# getMin(): O(1)
# - Access the last element of minStack.
#
#
# Space complexity: O(n)
#
# - stack stores n elements: O(n).
# - minStack stores n minimum values: O(n).
#
# Total: O(2n) = O(n)
#
# Each operation requires O(1) additional working space.
#
# Where:
# n = number of elements currently in the stack.