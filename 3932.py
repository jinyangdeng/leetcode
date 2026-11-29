"""
Original question: https://leetcode.com/problems/count-k-th-roots-in-a-range
很多 edge case，比如 l = 0 / r = 0的时候, log 会报错
那如果 l = 0, r = 0 呢？You cannot move it to l = 1, r = 1 because this will introduce an additional root

另一点是 rounding 怎么办？单纯的 "return max(0, floor(end) - ceil(start) + 1)" 可能会出问题
"""


from math import log, exp, ceil, floor

class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        if l == 0 and r == 0:
            return 1
        res = 0
        if l == 0:
            l = 1
            res = 1
        start = exp(log(l) / k)
        end = exp(log(r) / k)

        # May lead to rounding issues
        # return max(0, floor(end) - ceil(start) + 1)

        res += max(0, floor(end) - ceil(start) + 1)
        othercandidates = set([ceil(start) -1, floor(end) + 1])
        for o in othercandidates:
            if l <= o ** k <= r:
                res += 1

        return max(0, res)