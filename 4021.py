"""
Original question: https://leetcode.com/problems/minimum-operations-to-make-a-rotated-palindrome-i
A simple O(n^2) simulation approach
"""


class Solution:
    def minOperations(self, s: str) -> int:
        res = float('inf')

        for numRotation in range(len(s)):
            news = s[i:] + s[:i]
            curr = 0
            left, right = 0, len(news) - 1
            while left < right:
                curr += min(abs(ord(news[left]) - ord(news[right])), 26 - abs(ord(news[left]) - ord(news[right])))
                left += 1
                right -= 1
            res = min(res, numRotation + curr)
        
        return res
