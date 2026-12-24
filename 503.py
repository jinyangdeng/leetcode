"""
Original problem: https://leetcode.com/problems/next-greater-element-ii
注意不要把 prevIdx 命名成 idx, 这样会导致 idx 的 value 被篡改
"""

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        res = [-1] * len(nums)

        nums.extend(nums)

        stack = []
        for idx, num in enumerate(nums):
            print(res, stack)
            while stack and stack[-1][1] < num:
                prevIdx, _ = stack.pop()
                if prevIdx < len(res):
                    res[prevIdx] = num
            stack.append([idx, num])

        return res
