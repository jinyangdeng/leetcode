"""
Original Question: https://leetcode.com/problems/merge-close-characters
还算比较容易的，只要是要记得留意 removed 的 index，才能正确计算出在 lastSeen 和当前 index 之间有多少个被删除的元素，而非用一个全局的 removedCount 来计算
"""

import bisect


class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        res = []
        lastSeen = [None] * 26
        removed = []
        for idx, char in enumerate(s):
            charIdx = ord(char) - ord('a')
            if lastSeen[charIdx] != None:
                numRemovedBetweenLastSeenAndMe = len(removed) - bisect.bisect_left(removed, lastSeen[charIdx])
                if lastSeen[charIdx] + k + numRemovedBetweenLastSeenAndMe >= idx:
                    removed.append(idx)
                    continue
            res.append(char)
            lastSeen[charIdx] = idx
        
        return "".join(res)
    