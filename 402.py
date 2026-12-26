"""
Original problem: https://leetcode.com/problems/remove-k-digits
Worth re-doing
"""

class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []

        for char in num:
            while stack and stack[-1] > char and k > 0:
                stack.pop()
                k -= 1

            # No leading zeros
            if len(stack) == 0 and char == "0":
                continue

            stack.append(char)

        # Any more k left?
        for _ in range(k):
            if stack:
                stack.pop()

        res = "".join(stack)
        return res if res != "" else "0"