"""
Original problem: https://leetcode.com/problems/k-th-symbol-in-grammar
"""

class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        steps = []
        num = 2**(n - 1) - 1 + k
        while num != 1:
            if num & 1 == 1:
                steps.append("R")
            else:
                steps.append("L")
            num = num // 2
        steps.reverse()
        curr = 0
        for step in steps:
            if curr == 0:
                if step == "L":
                    curr = 0
                else:
                    curr = 1
            else:
                if step == "L":
                    curr = 1
                else:
                    curr = 0

        return curr
