"""
Original problem: https://leetcode.com/problems/top-k-frequent-elements
Part of Blind 75
"""

from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        return [e[0] for e in c.most_common(k)]
    