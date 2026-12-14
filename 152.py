"""
Original problem: https://leetcode.com/problems/maximum-product-subarray
Part of Blind 75
自己的解法有点 Kadane 的感觉
"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = float('-inf')
        if any(e == 0 for e in nums):
            res = 0
        
        non_zeros = []
        curr = []
        for num in nums:
            if num == 0:
                non_zeros.append(curr)
                curr = []
            else:
                curr.append(num)
        non_zeros.append(curr)

        non_zeros = [e for e in non_zeros if len(e) != 0]

        for l in non_zeros:
            curr = 1
            smallest_positive = 1
            largest_negative = None
            for e in l:
                curr *= e
                res = max(res, curr // smallest_positive)

                if curr < 0 and largest_negative is not None:
                    res = max(res, curr // largest_negative)
                if curr < 0:
                    if largest_negative is None:
                        largest_negative = curr
                    else:
                        largest_negative = max(curr, largest_negative)

        return res


"""
最优解
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMax, curMin = 1, 1
        res = - math.inf
        
        for n in nums:
            vals = (n, n * curMax, n * curMin)
            curMax, curMin = max(vals), min(vals)
			
            res = max(res, curMax)
            
        return res
"""