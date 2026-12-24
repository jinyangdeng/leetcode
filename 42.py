"""
Original problem: https://leetcode.com/problems/trapping-rain-water
"""

class Solution:
    def trap(self, height: list[int]) -> int:
        N = len(height)
        
        def helper(height: list[int]) -> list[bool]:
            hasHigherRight = [False] * N
            stack = []
            for idx, val in enumerate(height):
                while stack and stack[-1][1] < val:
                    prevIdx, _ = stack.pop()
                    hasHigherRight[prevIdx] = True
                stack.append([idx, val])
            return hasHigherRight

        hasHigherRight = helper(height)
        hasHigherLeft = helper(height[::-1])[::-1]

        isPotentialWall = [not (left and right) for left, right in zip(hasHigherLeft, hasHigherRight)]

        res = 0
        cumu = 0
        lastWallIdx = -1
        lastWallHeight = 0
        for idx, val in enumerate(height):
            if isPotentialWall[idx] == True:
                res += max(0, (idx - lastWallIdx - 1) * min(lastWallHeight, val) - cumu)
                cumu = 0
                lastWallIdx = idx
                lastWallHeight = val
            else:
                cumu += val

        return res
