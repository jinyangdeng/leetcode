"""
Original problem: https://leetcode.com/problems/move-pieces-to-obtain-a-string
"""

class Solution:
    def canChange(self, start: str, target: str) -> bool:
        ptr1, ptr2 = 0, 0

        while True:
            while ptr1 < len(start) and start[ptr1] == "_":
                ptr1 += 1
            while ptr2 < len(target) and target[ptr2] == "_":
                ptr2 += 1
            if ptr1 == len(start) or ptr2 == len(target):
                return ptr1 == len(start) and ptr2 == len(target)

            if start[ptr1] != target[ptr2]:
                return False

            # L can move left only (or not move at all). 
            # Hence a L's position in start must be >= its position in target 
            if start[ptr1] == "L" and ptr1 < ptr2:
                return False

            if start[ptr1] == "R" and ptr1 > ptr2:
                return False

            ptr1 += 1
            ptr2 += 1
            