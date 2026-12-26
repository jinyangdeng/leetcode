"""
Original problem: https://leetcode.com/problems/jump-game-ii
Worth re-doing
"""


class Solution:
    def jump(self, nums: list[int]) -> int:
        res = 0
        curr_end, curr_reachable = 0, 0

        for idx, num in enumerate(nums[:-1]):
            curr_reachable = max(curr_reachable, idx + num)

            if idx == curr_end:
                res += 1
                curr_end = curr_reachable

        return res

# from collections import deque

# class Solution:
#     def jump(self, nums: list[int]) -> int:
#         N = len(nums)
#         if N == 1:
#             return 0

#         # max_reachable, num_step
#         q = deque([[nums[0], 1]])

#         for idx in range(1, N):
#             num = nums[idx]
#             if q[0][0] < idx:
#                 q.popleft()

#             min_step_to_reach_here = q[0][1]
#             if idx == N - 1:
#                 return min_step_to_reach_here
            
#             reachable = idx + num
#             if len(q) == 1:
#                 q.append([reachable, min_step_to_reach_here + 1])
#             else:
#                 q[1][0] = max(q[1][0], reachable)
