"""
Original question: https://leetcode.com/problems/longest-substring-without-repeating-characters
Part of Blind 75
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        lastSeen = dict()
        res = 0
        for right, char in enumerate(s):
            if char in lastSeen:
                targetLeft = lastSeen[char]
                while left <= targetLeft:
                    del lastSeen[s[left]]
                    left += 1
            res = max(res, right - left + 1)        
            lastSeen[char] = right

        return res