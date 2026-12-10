"""
Original problem: https://leetcode.com/problems/decode-ways
Part of Blind 75
比较值得做的 dp 题目
"""



class Solution:
    def numDecodings(self, s: str) -> int:
        eligibleNumbers = set([str(i) for i in range(1, 27)])

        pprev = 1
        prev = 1

        for idx in range(len(s)):
            new = 0
            if s[idx] in eligibleNumbers:
                new = prev
            if idx >= 1 and s[idx - 1:idx + 1] in eligibleNumbers:
                new += pprev
            
            pprev, prev = prev, new

        return prev

"""
class Solution:
    def numDecodings(self, s: str) -> int:
        eligibleNumbers = set([str(i) for i in range(1, 27)])

        @lru_cache(maxsize = None)
        def dp(idx):
            if idx == -1:
                return 1

            res = 0
            if s[idx] in eligibleNumbers:
                res += dp(idx - 1)

            if idx >= 1 and s[idx - 1:idx + 1] in eligibleNumbers:
                res +=  dp(idx - 2)
            
            return res

        return dp(len(s) - 1)
"""