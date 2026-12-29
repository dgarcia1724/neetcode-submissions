# 71. Simplify Path

# 1. Problem:
# Given an absolute Unix file path, return its simplified canonical path.
#
# "."  represents the current directory.
# ".." represents the parent directory.
# Multiple consecutive slashes are treated as a single slash.
# All other names, including "..." and "....", are valid names.


# 2. Examples:
# Input: path = "/neetcode/practice//...///../courses"
# Output: "/neetcode/practice/courses"
#
# Input: path = "/..//"
# Output: "/"
#
# Input: path = "/..//_home/a/b/..///"
# Output: "/_home/a"


# 3. Approach (Stack):
# I'll use a stack to keep track of the directories in our current path.
# A stack is ideal because moving to the parent directory requires
# removing the most recently added directory (LIFO).
#
# Split the path by "/" and process each component:
# - If it's empty or ".", skip it.
# - If it's "..", pop from the stack if it's not empty.
# - Otherwise, append it to the stack as a valid name.
#
# Finally, join the remaining directories with "/" and prepend
# a leading slash to construct the canonical absolute path.


# 4. Implementation:
class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        # Split the path into individual components in O(N) time.
        for directory in path.split("/"):

            # Ignore empty components and references to the current directory.
            if directory == "" or directory == ".":
                continue

            # Move to the parent directory by removing the most
            # recently added directory, if one exists.
            if directory == "..":
                if stack:
                    stack.pop()

            # Otherwise, this is a valid directory or file name.
            else:
                stack.append(directory)

        # Join the remaining directories with exactly one slash
        # and prepend a slash to ensure the path is absolute.
        return "/" + "/".join(stack)


# 5. Time & Space Complexity:

# Time: O(N)
# - Splitting the path into components: O(N)
# - Processing all components: O(N)
# - Stack append: O(1) amortized per operation
# - Stack pop: O(1) per operation
# - Joining the remaining components: O(N)
# - Prepending the leading slash: O(N)
# Total: O(N + N + N + N) = O(N)

# Space: O(N)
# - List of components created by split(): O(N)
# - Stack storing valid directory names: O(N)
# - Total: O(N)
#
# N = length of the input path.