"""
Original problem: https://prachub.com/coding-questions/find-the-longest-matching-wildcard-ip-pattern-for-a-target-address
"""

def longest_matching_pattern(patterns, target):
    best_match = -1
    res = ""

    target = target.split(".")
    for pattern in patterns:
        pattern = pattern.split(".")
        current_match = 0
        isMatch = True
        for p, t in zip(pattern, target):
            if p == "*":
                continue
            elif p == t:
                current_match += 1
            else:
                isMatch = False
        if isMatch and current_match > best_match:
            best_match = current_match
            res = ".".join(pattern)
    return res
