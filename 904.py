"""
Original problem: https://leetcode.com/problems/fruit-into-baskets
"""


class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        cntr = dict()
        left = 0
        res = 0
        for right, fruit in enumerate(fruits):
            cntr[fruit] = cntr.get(fruit, 0) + 1

            while len(cntr) > 2:
                cntr[fruits[left]] -= 1
                if cntr[fruits[left]] == 0:
                    del cntr[fruits[left]]
                left += 1

            res = max(res, right - left + 1)

        return res