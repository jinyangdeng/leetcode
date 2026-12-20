"""
Original problem: https://prachub.com/coding-questions/total-reserved-seats-per-flight-after-many-range-bookings
"""

from itertools import accumulate
def flight_seat_totals(n, bookings):
    helper = [0] * (n+2)
    for first, last, seats in bookings:
        helper[first] += seats
        helper[last + 1] -= seats
    # Remove the last helper
    helper.pop()
    # Convert back to index 0
    helper.pop(0)

    return list(accumulate(helper, lambda x,y:x+y))
