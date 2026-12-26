"""
Original problem: https://leetcode.com/problems/largest-number
Worth re-doing

很容易产生的一个误区是尝试把 self.val & other.val extend 到同样的长度
但其实可以想做：我放在对方后面比较好，还是放在对方前面比较好？
"""

class Entry:
    def __init__(self, val: int):
        self.val = str(val)

    def __lt__(self, other):
        if other.val + self.val > self.val + other.val:
            return True
        return False

class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        if all(e == 0 for e in nums):
            return "0"
        entries = [Entry(num) for num in nums]
        entries.sort(reverse=True)
        return "".join(entry.val for entry in entries)