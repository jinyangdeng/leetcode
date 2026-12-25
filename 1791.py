"""
Original problem: https://leetcode.com/problems/find-center-of-star-graph
"""

from collections import Counter

# As per problem description, we wouldn't have a snowflake pattern like such
#    .       .
#     \     /
#.   .-.   .-.  .
# \     \ /    / 
#   . -  . - . 
# /     / \    \ 
#.   .-.   .-.  .
#     /     \
#    .       .
# Hence, we just need to look for node that appears more than once
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return next(iter(set(edges[0]).intersection(set(edges[1]))))

# class Solution:
#     def findCenter(self, edges: list[list[int]]) -> int:
#         cnt = Counter()
#         for a, b in edges:
#             cnt[a] += 1
#             cnt[b] += 1
#         return cnt.most_common(1)[0][0]