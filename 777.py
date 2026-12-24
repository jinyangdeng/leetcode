"""
Original problem: https://leetcode.com/problems/swap-adjacent-in-lr-string
Worth re-doing
"""

class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        ptr1, ptr2 = 0, 0

        # MISTAKE: Cannot use "ptr1 < len(start) and ptr2 < len(result)"
        # 因为:
        # start = "XL", result "LX"
        # ptr1 = 1 时 和 ptr2 = 0 对比，然后变成了 ptr1 = 2, ptr2 = 1
        # ptr2 还没来得及 skip 所有的 X 就 break out of the loop 了
        while True:
            while ptr1 < len(start) and start[ptr1] == "X":
                ptr1 += 1
            while ptr2 < len(result) and result[ptr2] == "X":
                ptr2 += 1

            if ptr1 == len(start) or ptr2 == len(result):
                return ptr1 == len(start) and ptr2 == len(result)

            # The relative position of L and R should be kept the same, since
            # LR cannot become RL and vice versa
            if start[ptr1] != result[ptr2]:
                return False

            # L can move left
            # Hence, if we compare the positions of L in start and result
            # The former should be bigger or equal to the latter
            print(ptr1, ptr2, start[ptr1] == "L" and ptr1 < ptr2)
            if start[ptr1] == "L" and ptr1 < ptr2:
                return False

            # R can move right
            # Hence, if we compare the positions of R in start and result
            # The former should be smaller or equal to the latter
            if start[ptr1] == "R" and ptr1 > ptr2:
                return False

            ptr1 += 1
            ptr2 += 1

# class Solution:
#     def canTransform(self, start: str, result: str) -> bool:
#         if any(start.count(char) != result.count(char) for char in "XLR"):
#             return False

#         def countOnLeft(chars: str, target: str, basis: str) -> list[int]:
#             res = []
#             cnt = 0
#             for char in chars:
#                 if char == target:
#                     cnt += 1
#                 elif char == basis:
#                     res.append(cnt)
#             return res

#         return (countOnLeft(start, "R", "L") == countOnLeft(result, "R", "L") 
#                 and 
#                 all(original >= final for original, final in zip(countOnLeft(start, "X", "L"), countOnLeft(result, "X", "L")))
#                 and
#                 countOnLeft(start, "L", "R") == countOnLeft(result, "L", "R") 
#                 and
#                 all(original <= final for original, final in zip(countOnLeft(start, "X", "R"), countOnLeft(result, "X", "R")))
#                 )
