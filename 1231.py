"""
Original problem: https://leetcode.com/problems/divide-chocolate
"""

class Solution:
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:
        left, right = 0, sum(sweetness)

        def dividable(minSweetness: int) -> bool:
            currTotal = 0
            chunks = 0
            for s in sweetness:
                currTotal += s
                if currTotal >= minSweetness:
                    currTotal = 0
                    chunks += 1
            return chunks >= k + 1

        while left < right:
            mid = (left + right + 1) // 2
            if dividable(mid):
                left = mid
            else:
                right = mid - 1

        return left