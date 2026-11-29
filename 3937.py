"""
Original question: https://leetcode.com/problems/minimum-operations-to-make-array-modulo-alternating-i
就这个 min(abs(x - val), k - abs(x - val)) 稍微需要动点脑筋
"""


class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        odd_vals = [num%k for idx, num in enumerate(nums) if idx % 2 == 0]
        even_vals = [num%k for idx, num in enumerate(nums) if idx % 2 == 1]

        res = float('inf')

        for x in range(0, k):
            for y in range(0, k):
                if x == y:
                    continue
                total = 0
                # make everything in odd_vals % k == x
                total += sum(min(abs(x - val), k - abs(x - val)) for val in odd_vals)
                # make everything in even_vals % k == y
                total += sum(min(abs(y - val), k - abs(y - val)) for val in even_vals)

                res = min(res, total)
        
        return res