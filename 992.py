"""
Original problem: https://leetcode.com/problems/subarrays-with-k-different-integers
Worth re-doing
"""

class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        counter = dict()

        res, left, prefix = 0, 0, 0

        for num in nums:
            counter[num] = counter.get(num, 0) + 1

            if len(counter) > k:
                del counter[nums[left]]
                left += 1
                prefix = 0

            while counter[nums[left]] > 1:
                counter[nums[left]] -= 1
                left += 1
                prefix += 1

            if len(counter) == k:
                res += prefix + 1

        return res

# My own solution
# class Solution:
#     def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:

#         counter = dict()

#         res = 0
#         left_bound, right_bound = -1, -1
#         left = -1

#         for num in nums:
#             counter[num] = counter.get(num, 0) + 1

#             # When does left_bound move? When an "unseen" element is added to the counter, causing its size to exceed k
#             # Where does it move until? The last element that was removed to restore counter back to size k
#             while len(counter) > k:
#                 left += 1
#                 counter[nums[left]] -= 1
#                 if counter[nums[left]] == 0:
#                     del counter[nums[left]]
#                 left_bound = left


#             # Now, when the right_bound moves, it should not cause the size of counter to reduce, because that will invalidate the above logic
            
#             # Where should it move until? Until the location of an element, where if we remove it, it will cause size of counter to fall below k
#             while len(counter) == k:
#                 if counter[nums[left + 1]] == 1:
#                     right_bound = left + 1
#                     break
#                 else:
#                     left += 1
#                     counter[nums[left]] -= 1
         

#             res += (right_bound - left_bound)
#         return res
