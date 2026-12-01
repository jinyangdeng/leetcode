"""
Original question: https://leetcode.com/problems/design-bus-seat-booking-system
"""


class BusBooking:

    def __init__(self, n: int):
        self.seats = dict()
        self.total = 0

    def toggle(self, seat: str) -> None:
        cost = 1
        if seat[0] == "A" or seat[0] == "D":
            adjacentSeat = "B" if seat[0] == "A" else "C"
            adjacentSeat += seat[1:]
            if adjacentSeat in self.seats:
                cost = 3
        if seat not in self.seats:
            self.seats[seat] = cost
            self.total += cost
        else:
            cost = self.seats[seat]
            self.total -= cost
            del self.seats[seat]

    def getTotalTime(self) -> int:
        return self.total

    def getMinTime(self) -> int:
        return len(self.seats)