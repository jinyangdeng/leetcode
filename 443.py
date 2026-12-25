"""
Original problem: https://leetcode.com/problems/string-compression
"""

class Solution:
    def compress(self, chars: list[str]) -> int:
        prevChar = None
        length = 0
        left = 0

        for char in chars:
            if char == prevChar:
                length += 1
                continue
            else:
                if prevChar is not None:
                    chars[left] = prevChar
                    left += 1
                    if length > 1:
                        for numChar in str(length):
                            chars[left] = numChar
                            left += 1

                prevChar = char
                length = 1

        if prevChar is not None:
            chars[left] = prevChar
            left += 1
            if length > 1:
                for numChar in str(length):
                    chars[left] = numChar
                    left += 1

        return left