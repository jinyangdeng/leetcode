"""
Original problem: https://prachub.com/coding-questions/count-subarrays-with-exactly-k-distinct-values
"""

def count_subarrays_with_k_distinct(nums, k):
    N = len(nums)
    tight_left = [None] * N

    left = 0
    counter = dict()
    for right, val in enumerate(nums):
        counter[val] = counter.get(val, 0) + 1
        while len(counter) >= k:
            counter[nums[left]] -= 1
            if counter[nums[left]] == 0:
                del counter[nums[left]]
            left += 1
        tight_left[right] = left - 1

    loose_left = [None] * N
    left = 0
    counter = dict()
    for right, val in enumerate(nums):
        counter[val] = counter.get(val, 0) + 1
        while len(counter) > k:
            counter[nums[left]] -= 1
            if counter[nums[left]] == 0:
                del counter[nums[left]]
            left += 1
        loose_left[right] = left - 1

    return sum(max(0, tl - ll) for tl, ll in zip(tight_left, loose_left))