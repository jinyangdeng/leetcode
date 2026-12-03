"""
Original question: https://leetcode.com/problems/container-with-most-water
Part of Blind 75
值得注意的是: 这个 opposingHeight 不一定比 val 高，因为 if stack contains all number smaller than val, 那么即使你拿最大的，也比 val 小
"""


from bisect import bisect_left


class Solution:
    def maxArea(self, height: list[int]) -> int:
        return max(self.helper(height), self.helper(height[::-1]))
    
    def helper(self, nums):
        stack = []
        res = 0
        for idx, val in enumerate(nums):
            if stack:
                opposingHeight, opposingIdx = stack[min(len(stack) - 1, bisect_left(stack, [val, 0]))]
                res = max(res, min(val, opposingHeight) * (idx - opposingIdx))
            
            if not stack or stack[-1][0] < val:
                stack.append([val, idx])
        
        return res