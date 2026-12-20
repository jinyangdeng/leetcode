"""
Original problem: https://prachub.com/coding-questions/sum-of-all-subarrays-whose-elements-rise-or-fall-by-exactly-one-at-each-step
"""
# This takes O(1) space
def sum_of_step_subarrays(nums):
    MOD = 1_000_000_007

    direction = None
    length = 0
    res = 0
    curr = 0
    for idx, num in enumerate(nums):
        if idx > 0:
            step = nums[idx] - nums[idx - 1]
        else:
            step = None
        
        if idx > 0 and step in [-1, 1] and step == direction:
            length += 1
        elif idx > 0 and step in [-1, 1] and step != direction:
            curr = nums[idx - 1]
            length = 2
        else:
            curr = 0
            length = 1

        direction = step
        curr += (num * length)
        curr %= MOD 
        res += curr
        res %= MOD

    return res



"""
# Original approach
# This takes O(n) space
def sum_of_step_subarrays(nums):
    MOD = 1_000_000_007

    increasing_subarrays = []
    subarray = []
    for num in nums:
        if not subarray:
            subarray.append(num)
        elif subarray[-1] + 1 != num:
            if len(subarray) >= 2:
                increasing_subarrays.append(subarray)
            subarray = [num]
        else:
            subarray.append(num)
    if len(subarray) >= 2:
        increasing_subarrays.append(subarray)
    
    decreasing_subarrays = []
    subarray = []
    for num in nums:
        if not subarray:
            subarray.append(num)
        elif subarray[-1] - 1 != num:
            if len(subarray) >= 2:
                increasing_subarrays.append(subarray)
            subarray = [num]
        else:
            subarray.append(num)
    if len(subarray) >= 2:
        decreasing_subarrays.append(subarray)
    
    res = sum(nums) % MOD
    subarrays = increasing_subarrays + decreasing_subarrays
    for subarray in subarrays:
        total = 0
        curr = 0
        for idx, val in enumerate(subarray):
            curr += (val * (idx + 1))
            curr %= MOD
            total += curr
            total %= MOD
        total -= sum(subarray)
        total %= MOD

        res += total
        res %= MOD
    
    return res
"""