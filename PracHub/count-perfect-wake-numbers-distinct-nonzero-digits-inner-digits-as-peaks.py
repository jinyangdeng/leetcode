"""
Original problem: https://prachub.com/coding-questions/count-perfect-wake-numbers-distinct-nonzero-digits-inner-digits-as-peaks
"""

def count_perfect_wake_numbers(low, high):
    return sum(isWake(num) for num in range(low, high + 1))

def isWake(num: int):
    num = str(num)
    if any(digit == '0' for digit in num):
        return False
    cnt = Counter(list(num))
    if any(cnt[key] > 1 for key in cnt):
        return False
    if len(num) >= 4:
        return False
    elif len(num) == 3:
        return int(num[1]) > int(num[0]) and int(num[1]) > int(num[2])
    else:
        return True
    