"""
Original question: https://leetcode.com/problems/valid-parentheses
Part of Blind 75
Worth re-doing
记住最后要 return 的是 len(stack) == 0，并非 True，因为可能会出现 s = "(" 这种情况
"""



class Solution:
    def isValid(self, s: str) -> bool:
        opening = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        stack = []
        for char in s:
            if char not in opening:
                stack.append(char)
            else:
                if not stack:
                    return False
                if stack[-1] != opening[char]:
                    return False
                stack.pop()
        return len(stack) == 0