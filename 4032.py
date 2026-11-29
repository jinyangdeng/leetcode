"""
Original question: https://leetcode.com/problems/longest-subarray-with-at-most-k-distinct-prime-factors
准备想把 sieve 放进 init 的，但这样会 TLE
应该是 grading 的时候每个 test case 都会重新初始化一个 Solution 对象
"""


class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        mmax = max(nums) + 1
        self.sieve = [[] for i in range(mmax)]
        for num in range(2, mmax):
            if len(self.sieve[num]) > 0:
                continue
            start = num
            while start < mmax:
                self.sieve[start].append(num)
                start += num

        res = 0
        left = 0
        cntr = dict()
        for right, num in enumerate(nums):
            factors = self.sieve[num]
            for f in factors:
                cntr[f] = cntr.get(f, 0) + 1

            while len(cntr) > k:
                factors = self.sieve[nums[left]]
                for f in factors:
                    cntr[f] -= 1
                    if cntr[f] == 0:
                        del cntr[f] 
                left += 1
            res = max(res, right - left + 1)

        return res
        