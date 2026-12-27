"""
Original problem: https://leetcode.com/problems/longest-common-prefix
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        i = 0
        while True:
            if any(len(element) <= i for element in strs):
                break
            if len(set([element[i] for element in strs])) != 1:
                break

            i += 1

        return strs[0][:i]