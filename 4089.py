"""
Original question: https://leetcode.com/problems/count-subarrays-with-loose-bounds
"""


class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        res = 0
        subarrays = []
        curr = 0
        for num in nums:
            if not (minK <= num <= maxK):
                subarrays.append(curr)
                curr = 0
            else:
                curr += 1
        subarrays.append(curr)
        
        return sum(e * (e + 1) // 2 for e in subarrays)