"""
Original question: https://leetcode.com/problems/count-valid-k-distance-strings
Just remember MOD is 1_000_000_007, not 1_000_007
"""

class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return pow(26, k, 1_000_000_007) * pow(25, n - k, 1_000_000_007) % 1_000_000_007