"""
Original question: https://leetcode.com/problems/minimum-operations-to-make-the-array-parity-alternating
还好，就是要注意那些 = (mmin + mmax) // 2 的数，可能会有两种选择
但写得非常乱
"""


from typing import List


class Solution:
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        mmax = max(nums)
        mmin = min(nums)

        # odd, even, odd
        helper = []
        answer_1_1 = 0
        undecidedIdx = set()
        for idx, num in enumerate(nums):
            if idx % 2 == 0:
                # I need to be odd
                if num % 2 == 1:
                    # I am already odd
                    helper.append(num)
                else:
                    # I am currently even
                    answer_1_1 += 1
                    helper.append(num + 1 if num <= (mmin + mmax) // 2 else num - 1)
                    # For those that = (mmin + mmax) // 2, I currently choose +=1, but let me track them
                    if num == (mmin + mmax) // 2:
                        undecidedIdx.add(idx)
            else:
                # I need to be even
                if num % 2 == 0:
                    # I am already even
                    helper.append(num)
                else:
                    # I am currently odd
                    answer_1_1 += 1
                    helper.append(num + 1 if num <= (mmin + mmax) // 2 else num - 1)
                    # For those that = (mmin + mmax) // 2, I currently choose +=1, but let me track them
                    if num == (mmin + mmax) // 2:
                        undecidedIdx.add(idx)
        answer_1_2 = max(helper) - min(helper)
        # What if for for those that = (mmin + mmax) // 2, I take a -=1 (instead of a +=1)?
        for idx in undecidedIdx:
            helper[idx] -= 2
        answer_1_2 = min(answer_1_2, max(helper) - min(helper))
        

        # even, odd, even
        helper = []
        answer_2_1 = 0
        undecidedIdx = set()
        for idx, num in enumerate(nums):
            if idx % 2 == 0:
                # I need to be even
                if num % 2 == 0:
                    # I am already even
                    helper.append(num)
                else:
                    # I am currently odd
                    answer_2_1 += 1
                    helper.append(num + 1 if num <= (mmin + mmax) // 2 else num - 1)
                    # For those that = (mmin + mmax) // 2, I currently choose +=1, but let me track them
                    if num == (mmin + mmax) // 2:
                        undecidedIdx.add(idx)
            else:
                # I need to be odd
                if num % 2 == 1:
                    # I am already odd
                    helper.append(num)
                else:
                    # I am currently even
                    answer_2_1 += 1
                    helper.append(num + 1 if num <= (mmin + mmax) // 2 else num - 1)
                    if num == (mmin + mmax) // 2:
                        undecidedIdx.add(idx)
        answer_2_2 = max(helper) - min(helper)
        for idx in undecidedIdx:
            helper[idx] -= 2
        answer_2_2 = min(answer_2_2, max(helper) - min(helper))

        return min([answer_1_1, answer_1_2], [answer_2_1, answer_2_2])
