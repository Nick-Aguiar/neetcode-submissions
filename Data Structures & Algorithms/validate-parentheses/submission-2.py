class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        pairs = {"(" : ")", "[" : "]", "{" : "}"}
        for char in s:
            if char in pairs.keys():
                stack.append(char)
            elif not stack:
                return False
            elif pairs[stack[-1]] != char:
                return False
            else:
                stack.pop()
        return not stack 
        