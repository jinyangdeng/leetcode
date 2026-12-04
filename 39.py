"""
Original question: https://leetcode.com/problems/combination-sum
Part of Blind 75
"""


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []

        def backtrack(idx, curr, ssum):
            if ssum == target:
                res.append(curr[:])
                return 
            for jdx in range(idx, len(candidates)):
                candidate = candidates[jdx]

                # If this candidate + ssum already exceeds target, then future candidates (which are greater than this candidate) will surely exceed
                if ssum + candidate > target:
                    break
                
                curr.append(candidate)
                backtrack(jdx, curr, ssum + candidate)
                curr.pop()
            
        backtrack(0, [], 0)
        return res