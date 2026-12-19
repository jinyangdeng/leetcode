"""
Original problem: https://prachub.com/coding-questions/plan-weekly-flights-between-cities-to-maximize-total-vacation-days
"""

from functools import lru_cache

def max_vacation_days(flights, days):
    numCities = len(days)
    numWeeks = len(days[0])

    @lru_cache(maxsize = None)
    def dp(week, city):
        if week == numWeeks:
            return 0
        # My reward for staying in this city during this week
        reward = days[city][week]
        next_step = dp(week + 1, city)
        for idx, reachable in enumerate(flights[city]):
            if reachable == 0:
                continue
            next_step = max(next_step, dp(week + 1, idx))

        return reward + next_step

    # Mistake: Originally I thought I can start from any city,
    # but even in week 0, I can only start from city 0 or cities reachable from city 0
    res = dp(0, 0)
    for idx, reachable in enumerate(flights[0]):
        if reachable == 0:
            continue
        res = max(res, dp(0, idx))
    return res
