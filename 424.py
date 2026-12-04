"""
Original problem: https://leetcode.com/problems/longest-repeating-character-replacement
Part of Blind 75
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        # 不需要用 string.ascii_uppercase
        for char in set(s):
            left = 0
            num_non_char = 0
            for right in range(len(s)):
                num_non_char += s[right] != char
                while num_non_char > k:
                    num_non_char -= s[left] != char
                    left += 1                

                res = max(res, right - left + 1)
        
        return res