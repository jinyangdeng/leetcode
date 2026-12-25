"""
Original problem: https://leetcode.com/problems/reverse-integer
"""

class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0
        magnitude = abs(x)
        sign = x // magnitude

        upper_limit = str(2 ** 31 - 1) if sign == 1 else str(2 ** 31)
        flipped = str(magnitude)[::-1]

        # Check if flipped is <= upper_limit
        if len(flipped) > len(upper_limit):
            return 0
        elif len(flipped) < len(upper_limit):
            return int(flipped) * sign
        else:
            for char1, char2 in zip(flipped, upper_limit):
                if int(char1) > int(char2):
                    return 0
                elif int(char1) < int(char2):
                    break
            return int(flipped) * sign
            