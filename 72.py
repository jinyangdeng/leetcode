"""
Original problem: https://leetcode.com/problems/edit-distance
Worth re-doing
"""

from functools import lru_cache


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        N1 = len(word1)
        N2 = len(word2)

        dp = list(range(N2 + 1))
        for i in range(1, N1 + 1):
            new = [i for _ in range(N2 + 1)]
            for j in range(1, N2 + 1):
                if word1[i - 1] == word2[j - 1]:
                    new[j] = dp[j - 1]
                else:
                    print(i, j)
                    new[j] = 1 + min(dp[j - 1], dp[j], new[j-1])
            dp = new
        return dp[-1]


# from functools import lru_cache


# class Solution:
#     def minDistance(self, word1: str, word2: str) -> int:
#         @lru_cache(maxsize=None)
#         def dp(ptr1, ptr2):
#             if ptr1 == -1:
#                 # e.g. I have used up all chars, did ptr2 reach the (left) end of word2? If not, I need to insert / delete characters
#                 return ptr2 + 1
#             elif ptr2 == -1:
#                 return ptr1 + 1

            
#             if word1[ptr1] == word2[ptr2]:
#                 return dp(ptr1 - 1, ptr2 - 1)
            
            
#             return 1 + min(dp(ptr1 - 1, ptr2 - 1), dp(ptr1 -1 ,ptr2), dp(ptr1, ptr2 - 1))


#         return dp(len(word1) - 1, len(word2) - 1)