"""
Original problem: https://prachub.com/coding-questions/count-attendance-records-of-length-n-with-fewer-than-two-absences-and-no-three-consecutive-late-days
"""

def count_eligible_records(n):
    MOD = 1_000_000_007

    # Outer: total_absent_days
    # Inner: consecutive_late_days
    dp = [[1 for _ in range(3)] for _ in range(2)]
    for _ in range(n):
        new = [[dp[absent_days][0] for _ in range(3)] for absent_days in range(2)]
        for late_days in range(3):
            new[0][late_days] += dp[1][0]
            new[0][late_days] %= MOD
        for absent_days in range(2):
            for late_days in range(2):
                new[absent_days][late_days] += dp[absent_days][late_days + 1]
                new[absent_days][late_days] %= MOD
        dp = new

    return dp[0][0]


"""
# By memoization
from functools import lru_cache

def count_eligible_records(n):
    MOD = 1_000_000_007

    @lru_cache(maxsize=None)
    def dp(idx, total_absent_days, consecutive_late_days):
        if idx == 0:
            return 1
        res = 0
        # I am present
        res += dp(idx - 1, total_absent_days, 0)
        # Can I be absent?
        if total_absent_days == 0:
            res += dp(idx - 1, 1, 0)
        # Can I be late?
        if consecutive_late_days <= 1:
            res += dp(idx - 1, total_absent_days, consecutive_late_days + 1)
        
        return res % MOD

    # A hacky way to bypass the recursion limit on PracHub by building up cache layer-by-layer
    for i in range(0, n):
        dp(i, 0, 0)
    return dp(n, 0, 0)
"""