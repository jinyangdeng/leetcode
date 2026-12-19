"""
Original problem: https://prachub.com/coding-questions/list-all-super-prime-cut-numbers-up-to-a-very-large-limit
"""

def isPrime(num):
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            return False
    return True

def super_prime_cuts(limit):
    res = [2, 3, 5, 7]

    if limit <= 7:
        return [e for e in res if e <= limit]
    
    curr = [2, 3, 5, 7]
    while curr:
        new = []
        for num in curr:
            possible_suffixes = [1, 3, 7, 9]
            for suffix in possible_suffixes:
                new_num = num * 10 + suffix
                if new_num > limit:
                    return res
                if not isPrime(new_num):
                    continue
                res.append(new_num)
                new.append(new_num)

        curr = new
    
    # Mistake: Edge case. The largest SPC number is actually 73939133, so if limit is higher than that, then we are out of the loop
    return res
