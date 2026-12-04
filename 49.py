"""
Original question: https://leetcode.com/problems/group-anagrams
Part of Blind 75
"""


from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)
        for s in strs:
            group[str(sorted(s))].append(s)
        return list(group.values())