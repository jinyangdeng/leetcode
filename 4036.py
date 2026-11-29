"""
Original question: https://leetcode.com/problems/lexicographically-largest-string-after-pair-transformations
This is easy
"""


import string


class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        # "aa" -> "b"  2 'a's produce 1 'b'
        # "aaaa" -> "c" 4 'a's produce 1 'c'
        # 2**25 'a's produce 1'z'
        req = [[2**(ord(char) - ord('a')), char] for char in string.ascii_lowercase]

        res = []
        for num in nums:
            r = []
            for i in range(25, -1, -1):
                chars_allowed = num // req[i][0]
                r.extend([req[i][1]] * chars_allowed)
                num -= chars_allowed * req[i][0]
            res.append("".join(r))

        return res 
