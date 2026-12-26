"""
Original problem: https://leetcode.com/problems/minimum-sum-of-squared-difference
"""


class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:        
        N = len(nums1)
        counter = dict()
        counter[0] = 0
        for num1, num2 in zip(nums1, nums2):
            absolute_diff = abs(num1 - num2)
            counter[absolute_diff] = counter.get(absolute_diff, 0) + 1

        key_val = [[key, counter[key]] for key in counter]
        key_val.sort()

        total = k1 + k2
        while total > 0:
            biggestDiff, count = key_val[-1]
            if biggestDiff == 0:
                return 0

            goalDiff = key_val[-2][0]
            kNeeded = (biggestDiff - goalDiff) * count
            if total >= kNeeded:
                total -= kNeeded
                key_val.pop()
                key_val[-1][1] += count
            else:
                # how many times can I make everyone decrease by -1
                times = total // count
                reachable = biggestDiff - times
                # how many people can I decrease by another -1
                further = total % count
                key_val.pop()
                key_val.append([reachable - 1, further])
                key_val.append([reachable, count - further])                
                total = 0

        return sum((diff ** 2) * count for diff, count in key_val)
