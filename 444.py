"""
Original question: https://leetcode.com/problems/sequence-reconstruction
"""


from collections import defaultdict
from itertools import pairwise


class Solution:
    def sequenceReconstruction(self, nums: list[int], sequences: list[list[int]]) -> bool:
        indegree = defaultdict(int)
        outgoing = defaultdict(list)
        
        for seq in sequences:
            for num1, num2 in pairwise(seq):
                indegree[num2] += 1
                outgoing[num1].append(num2)
        
        starting = [key for key in nums if indegree[key] == 0]
        
        while starting:
            if len(starting) > 1:
                return False
            num = starting.pop()
            for downstream in outgoing[num]:
                indegree[downstream] -= 1
                if indegree[downstream] == 0:
                    starting.append(downstream)

        return True
